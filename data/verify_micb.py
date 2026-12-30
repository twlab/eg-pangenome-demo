"""Check displayed path intervals and sequence edits against NCBI Nucleotide.
Run python3 verify_micb.py [--fetch]. No graph files or third-party packages required.
"""
import csv
import hashlib
import pathlib
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parent
REF_START, REF_END, TARGET = 31502001, 31505200, 31502371
def read_tsv(name):
    with (ROOT / name).open(encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))

def require(cond, message):
    if not cond:
        raise ValueError(message)

def sequence(acc, start, end):
    url = ("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore"
           f"&id={acc}&seq_start={start}&seq_stop={end}&rettype=fasta&retmode=text")
    file = ROOT / (acc + ".fa")
    if "--fetch" in sys.argv:
        time.sleep(0.45)
        data = subprocess.check_output(["curl", "-fsS", "--max-time", "25", url])
    else:
        data = file.read_bytes()
    header, *lines = data.decode("ascii").splitlines()
    require(header.split()[0] == f">{acc}:{start}-{end}", header)
    s = "".join(lines).upper()
    require(len(s) == end - start + 1 and set(s) <= set("ACGT"), acc)
    if "--fetch" in sys.argv:
        file.write_bytes(data)
    return s, url

def seqsha(s):
    return hashlib.sha256(s.encode("ascii")).hexdigest()

def replay(ref, events):
    # Convert each 1-based inclusive reference edit to a zero-based, half-open slice.
    out, pos = "", 0
    for e in events:
        locus = e["hg38_chr6"]
        a, b = (e[k].replace("-", "") for k in ("ref", "alt"))
        if locus.startswith("after "):
            lo = hi = int(locus.split()[1]) - REF_START + 1
            require(e['event'] == "insertion" and not a, e)
        else:
            loc = locus.split("-")
            lo, hi = int(loc[0]) - REF_START, int(loc[-1]) - REF_START + 1
        require(pos <= lo <= hi <= len(ref) and ref[lo:hi] == a, e)
        out += ref[pos:lo] + b
        pos = hi
    return out + ref[pos:]

def run():
    ref, url = sequence("NC_000006.12", REF_START, REF_END)
    changes = read_tsv("changes.tsv")
    results = [["release", "path", "interval", "strand", "edits", "reconstructed_bp",
                "NCBI_bp", "identical", "base_hg38_31502371_orientation", "native_accession_position",
                "NCBI_forward_sha256", "NCBI_oriented_sha256", "reconstructed_sha256", "NCBI_EFetch"]]
    results.append(["1+2","GRCh38#0",f"NC_000006.12:{REF_START}-{REF_END}", "+", 0, len(ref), len(ref),
                    "reference", ref[TARGET-REF_START], TARGET, seqsha(ref), seqsha(ref), "-", url])
    cases = {}
    for row in read_tsv("intervals.tsv"):
        release, path = row["release"], row["path"]
        if path == "GRCh38#0":
            require((row["contig"], int(row["start_1based"]), int(row["end_1based"])) ==
                    ("chr6", REF_START, REF_END), row)
            continue
        acc, strand = row["contig"], row["orientation"]
        start, end = int(row["start_1based"]), int(row["end_1based"])
        events = [e for e in changes if (e["release"], e["path"]) == (release, path)]
        require((release, path) not in cases and len(events) == int(row["changes"]), row)
        expected = replay(ref, events)
        forward, url = sequence(acc, start, end)
        require(strand in "+-" and len(forward) == int(row["length_bp"]), row)
        observed = forward if strand == "+" else forward.translate(str.maketrans("ACGT", "TGCA"))[::-1]
        cases[release, path] = observed
        # These specific windows have no events before TARGET and no indel at TARGET.
        require(all(int(e["hg38_chr6"].replace("after ", "").split("-")[0]) >= TARGET for e in events), row)
        offset = TARGET - REF_START
        position = start + offset if strand == "+" else end - offset
        results.append([release, path, f"{acc}:{start}-{end}", strand, len(events), len(expected), len(observed),
                        expected == observed, observed[offset], position, seqsha(forward), seqsha(observed), seqsha(expected), url])
    require(set(cases) == {(r, p) for r in ["1","2"] for p in ["HG00438#1","HG00438#2"]}, cases)
    with (ROOT / "verification.tsv").open("w", encoding="utf-8", newline="") as f:
        csv.writer(f, delimiter="\t", lineterminator="\n").writerows(results)
    for r in results:
        print(*r[:10], sep="\t")
    # Check whether the same donor differs across assembly releases.
    r1, r2 = cases["1","HG00438#1"], cases["2","HG00438#1"]
    require(cases["1","HG00438#2"] == cases["2","HG00438#2"], "HG00438#2 differs between releases")
    i = next(k for k, (a, b) in enumerate(zip(r1, r2)) if a != b)
    require(r1[i] == "T" and r1[:i] + r1[i + 1:] == r2, "HG00438#1 differs outside the T run")
    start = len(r1[:i].rstrip("T"))
    print(f"HG00438#1 T run from local base {start + 1}, hg38 orientation: release 1 = {i + 1 - start}, release 2 = {i - start}")
    print("HG00438#2 is identical across the two releases.")
    require(all(r[7] is True for r in results[2:]), "one or more sequence comparisons failed")

if __name__ == "__main__":
    run()

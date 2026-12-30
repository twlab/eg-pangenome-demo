"""Recalculate the MICB table spans and verify the included local examples."""

import csv
import hashlib
import json
from pathlib import Path

DATA = Path(__file__).resolve().parent


def rows(name):
    with (DATA / name).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def length(allele):
    return 0 if allele == "-" else len(allele)


def main():
    inputs = json.loads((DATA / "inputs.json").read_text(encoding="utf-8"))
    for key in ["graph", "pathIndex"]:
        expected = inputs["local"][key]
        content = (DATA.parent / expected["file"]).read_bytes()
        if len(content) != expected["size"] or hashlib.sha256(content).hexdigest() != expected["sha256"]:
            raise SystemExit("Unexpected size or SHA-256 for " + expected["file"])
    print("Local graph and index match their checksums.")

    start, end = map(int, inputs["interval"].split(":")[1].split("-"))
    reference_span = end - start + 1
    paths = [inputs["referencePath"], *inputs["samplePaths"]]
    pending = {(release, path): [] for release in ["1", "2"] for path in paths}
    for change in rows("changes.tsv"):
        pending[change["release"], change["path"]].append(change)

    for interval in rows("intervals.tsv"):
        release, path = interval["release"], interval["path"]
        events = pending.pop((release, path))
        delta = sum(length(row["alt"]) - length(row["ref"]) for row in events)
        span = int(interval["end_1based"]) - int(interval["start_1based"]) + 1
        if (span != reference_span + delta or span != int(interval["length_bp"])
                or len(events) != int(interval["changes"])):
            raise SystemExit(f"Check release {release} and path {path} in the two tables.")
        if path != inputs["referencePath"]:
            print(f"Release {release}  {path}  {len(events):2} changes  "
                  f"{reference_span} {delta:+} = {span} bp")
    if pending:
        raise SystemExit(f"Missing intervals for {list(pending)}")


if __name__ == "__main__":
    main()

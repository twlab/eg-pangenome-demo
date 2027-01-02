"""Check the public comparison links and lesson starting points without a network."""

import base64
import json
import re
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

ROOT = Path(__file__).resolve().parents[1]
MICB = "chr6:31502001-31505200"
INSERTION = "chr6:31498401-31498900"
ALU = "chr5:3994781-3995380"
HG00438 = ["HG00438#1", "HG00438#2"]
HG00621 = ["HG00621#1", "HG00621#2"]
# Pin coordinates here use the one-based positions in the guide.
VIEWS = {
    "micb": (MICB, "linear", HG00438, None, []),
    "tube": (MICB, "tube", HG00438, None, []),
    "variants": (MICB, "variants", HG00438, None, []),
    "release1": (MICB, "variants", HG00438, None, []),
    "insertion": (INSERTION, "walks", HG00438, None, []),
    "epigenome": (INSERTION, "epigenome", HG00438, None, []),
    "pin": (INSERTION, "epigenome", HG00438, 31498756, []),
    "junction": (INSERTION, "epigenome", HG00438, 31498624, []),
    "signals": (INSERTION, "tube", HG00438, None, ["ont"]),
    "accessibility": (INSERTION, "epigenome", ["HG01358#1", "HG02559#2"], None, ["ont", "pacbio"]),
    "rna": (INSERTION, "epigenome", ["HG01358#1", "HG00438#1"], None, ["rna"]),
    "ptprn2": ("chr7:157557784-157558383", "epigenome", HG00438[::-1], 157558159, []),
    "minus5": (ALU, "epigenome", HG00621, 3995075, []),
    "plus125": (ALU, "epigenome", HG00621, 3995205, []),
    "sva": ("chr20:5287271-5288270", "epigenome", ["HG04160#1", "HG00438#1"],
            "110256191+:6/110256191+:7", []),
}


def links(file):
    text = (ROOT / file).read_text(encoding="utf-8")
    pairs = re.findall(r"^\[(\w+)\]: (\S+)$", text, re.MULTILINE)
    assert len(pairs) == len(dict(pairs)), file
    assert set(re.findall(r"\]\[(\w+)\]", text)) == set(dict(pairs)), file
    return dict(pairs)


def check(name, url):
    parts = urlsplit(url)
    assert (parts.scheme, parts.netloc, parts.path) == ("https", "epigenomegateway.wustl.edu", "/browser/"), name
    query = parse_qs(parts.query, keep_blank_values=True)
    if name == "genomealign":
        assert not parts.fragment and query == {
            "genome": ["hg38"], "position": [INSERTION], "noDefaultTracks": ["1"],
            "hub": ["https://epgg.github.io/downloads/pangenome/micb-genomealign.json"],
        }, name
        return
    position, mode, lanes, pin, layers = VIEWS[name]
    assert query == {"genome": ["hg38"], "position": [position]}, name
    version, payload = parts.fragment.split(".", 1)
    assert version == "pangenome=1", name
    view = json.loads(base64.urlsafe_b64decode(payload + "=" * (-len(payload) % 4)))
    assert view["assembly"] == "hg38" and view["position"] == position, name
    assert view["graph"] == ("example-1" if name == "release1" else "hprc-2.1"), name
    assert view["mode"] == mode and view["lanes"] == lanes, name
    assert view["layers"] == layers and view["tracks"] == [], name
    assert bool(view.get("overlay")) == (mode in ("walks", "epigenome") or bool(layers)), name
    key = pin - 1 if isinstance(pin, int) else pin
    assert view.get("cpg") == (None if pin is None else {"row": 0, "key": key}), name
    boundary = {"start": 31498631, "end": 31498631} if mode == "walks" else None
    assert view.get("walk") == boundary, name


def main():
    if not __debug__:
        raise SystemExit("Run without -O to enable the link checks.")
    guide = links("examples.md")
    for name in [*VIEWS, "genomealign"]:
        check(name, guide[name])
    for file in ("README.md", "boundaries.md", "reproduce.md", "videos/README.md"):
        for name, url in links(file).items():
            assert url == guide[name], (file, name)
    starts = ["micb", "micb", "epigenome", "insertion", "insertion", "insertion", "pin"]
    for i, name in enumerate(starts, 1):
        assert links(f"videos/lesson-{i}.md")["live"] == guide[name], i
    print(f"Checked {len(VIEWS)} graph views, GenomeAlign and {len(starts)} lesson links.")


if __name__ == "__main__":
    main()

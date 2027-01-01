"""Check one EG3 boundary CpG export for the MICB insertion on HG00438#1 at −8 bp."""

import argparse
import csv
import math
from statistics import mean


def check(condition, message):
    if not condition:
        raise ValueError(message)


def verify(rows):
    start, width = 31450347, 178  # One-based native coordinates, including both ends.
    lo, hi, shift = -8, 9, -8
    expected = {
        "graph_sha256": "a5d9a9ec9f4e56f553741de8b5baf9538ef2d7e4a17493f596b145df97c8e8dd",
        "reference": "chr6", "insertion_after_1based": 31498631,
        "left_flank": "163263372+", "right_flank": "163263382+",
        "sample_haplotype": "HG00438#1", "native_contig": "CM089172.1", "orientation": "+",
        "graph_start_1based": start, "graph_end_inclusive": start + width - 1,
        "min_shift_bp": lo, "max_shift_bp": hi, "shift_bp": shift,
        "selected_start_1based": start + shift, "selected_end_inclusive": start + shift + width - 1,
    }
    check(len(rows) == 17, "Expected 17 pairs. Export HG00438#1 at −8 bp.")
    graph, selected, stable, seen = set(), set(), set(), set()
    scores = {}
    for line, row in enumerate(rows, 2):
        check(None not in row and None not in row.values(), f"Malformed row on line {line}")
        for key, value in expected.items():
            check(row[key] == str(value), f"Expected {key} = {value} on line {line}")
        c, g = int(row["native_C_1based"]), int(row["native_G_1based"])
        check(g == c + 1 and not seen.intersection((c, g)), f"Invalid or repeated pair on line {line}")
        seen.update((c, g))

        # Keep each placement in which BOTH bases fall inside the 178 bp window.
        placements = {s for s in range(lo, hi + 1) if start + s <= c and g < start + s + width}
        check(placements, f"Pair outside every placement at {c}")
        if len(placements) == hi - lo + 1:
            stable.add(c)
        kind = "stable" if c in stable else "boundary-dependent"
        check(row["membership"] == kind, f"Expected {kind} at {c}")
        for name, offset, group in [("graph", 0, graph), ("selected", shift, selected)]:
            inside = offset in placements
            check(row[f"in_{name}_interval"] == str(inside).lower(), f"Check {name} membership at {c}")
            if inside:
                group.add(c)

        status, value = row["status"], row["ONT_5mC_percent"]
        assembly = row["assembly"]
        check(assembly == "GCA_018472595.2" or (not assembly and status == "unavailable"),
              f"Unexpected assembly at {c}")
        if status == "measured":
            scores[c] = float(value)
            check(0 <= scores[c] <= 100, f"Invalid 5mC percentage at {c}")
        else:
            check(status in ("unavailable", "missing", "error") and not value, f"Check ONT status at {c}")

    entered, left = selected - graph, graph - selected
    counts = len(graph), len(selected), len(stable), len(entered), len(left)
    check(counts == (15, 15, 13, 2, 2), "Unexpected MICB membership counts")
    print("Graph %d, selected %d, stable %d, entered %d, left %d" % counts)
    print("Native C positions entered", sorted(entered), "and left", sorted(left))
    for name, group in [("graph", graph), ("selected", selected)]:
        field = name + "_mean_percent"
        if len(scores) == len(rows):
            value = mean(scores[c] for c in group)
            check(all(math.isclose(float(r[field]), value, abs_tol=1e-9) for r in rows),
                  f"Incorrect {field}")
            print(f"{name.capitalize()} mean 5mC {value:.2f}%")
        else:
            check(all(not r[field] for r in rows), f"Expected blank {field} with incomplete ONT data")
    if len(scores) < len(rows):
        print(f"ONT available for {len(scores)} of {len(rows)} pairs. Means withheld.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tsv", help="File from Export boundary CpGs")
    args = parser.parse_args()
    try:
        with open(args.tsv, encoding="utf-8-sig", newline="") as stream:
            reader = csv.DictReader(stream, delimiter="\t")
            fields = reader.fieldnames or []
            check(len(fields) == len(set(fields)), "Duplicate column names")
            verify(list(reader))
    except (OSError, csv.Error, KeyError, ValueError) as error:
        parser.error(f"Check the boundary export. {error}")

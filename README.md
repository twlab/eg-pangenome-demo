# Compare two haplotypes in the WashU Epigenome Browser

**[Open MICB in the browser][micb]** · [Live examples by figure](examples.md) · [Seven video lessons](videos/) · [YouTube playlist](https://www.youtube.com/playlist?list=PLURp6cXW8gkc)

**Which copy of the MICB region in sample HG00438 carries an A where hg38 has a G?** Open a 3,200-base window, follow both haplotypes through a human pangenome graph, then check your answer against a second graph release.

The first link opens both paths in the **Full** browser. Start at [step 2](#2-read-each-row-against-the-ruler) once the rows appear. To open the panel yourself, follow step 1. No account or installation is needed. If your mirror uses Basic, use the public links here or [run the tested Full release](reproduce.md#run-the-tested-browser).

| Explore | Open a live example | What to look for |
| --- | --- | --- |
| MICB insertion | [Walks][insertion] · [Methylation][pin] | Which CpGs enter and leave a 178 bp insertion when its boundary moves? |
| Alu insertions | [PTPRN2][ptprn2] · [Chromosome 5][minus5] | Compare the pinned site on the two haplotypes of one donor. |
| SVA insertion | [Chromosome 20][sva] | Follow a shared CpG across a 40 bp shift between two donors. |

[Match each figure and table to the analysis code](examples.md#figures-and-tables) or [try the scored MICB exercise offline](boundaries.md#try-the-scored-example-offline).

## 1. Open MICB

1. Choose **Human (hg38)** in the genome picker. Use a single chromosome view.
2. Choose **Apps → Pangenome**.
3. Under **HPRC release 2 · GRCh38**, click **Open at MICB**. This jumps to `chr6:31502001-31505200` on hg38. The neighboring **Open HPRC v2.1** button keeps the current position. Save the lower **MICB** button for the release 1 exercise.

![The graph picker shows Open at MICB in the release 2 row and the MICB insertion and PTPRN2 shortcuts alongside it.](img/Picker.png)

The browser reads portions of the [HPRC release 2 graph](https://s3-us-west-2.amazonaws.com/human-pangenomics/index.html?prefix=pangenomes/freeze/release2/minigraph-cactus/v2.1/hprc-v2.1-mc-grch38/) and a matching WashU path index. No whole-genome download is needed. Look for **Graph a5d9a9ec9f4e · Index v2**. The graph is Minigraph-Cactus v2.1. The index has its own format number.

## 2. Read each row against the ruler

In **Linear**, keep `HG00438#1` and `HG00438#2` selected. The horizontal scale follows hg38. Each label at left shows the bases covered on that path's own contig, using one-based, inclusive coordinates. The plus signs mean both segments run forward relative to hg38.

![The linear panel shows the GRCh38 reference above the two HG00438 haplotypes.](img/Linear.png)

| Path | Displayed interval | Span |
| --- | --- | ---: |
| GRCh38#0 | `chr6:31502001-31505200` | 3,200 bp |
| HG00438#1 | `CM089172.1:31453895-31457092` | 3,198 bp |
| HG00438#2 | `CM089191.1:31430540-31433741` | 3,202 bp |

The two rows cover different numbers of bases even though they share a horizontal scale. Insertions, deletions and replacements can change the amount of sequence between shared graph positions.

## 3. Follow a difference through two views

Select **[Tube][tube]**. Follow the first upward bend in the teal path near the left edge. Which path follows the gray reference there? The curves show differences for the selected paths. Their heights do not measure event length or frequency.

![Only the teal HG00438#1 path bends at the first difference.](img/Tube.png)

Select **[Variants][variants]**. Purple marks substitutions, green insertions, red deletions and orange replacements. Closely spaced markers may overlap. Hover over the leftmost purple arc in the first sample row and read the detail below the plot.

![Variants are colored by the kind of sequence change along each sample path.](img/Variants.png)

**Answer.** At hg38 `chr6:31,502,371`, **HG00438#1** carries A and **HG00438#2** carries the reference G. The first path's coordinate is `CM089172.1:31,454,265` and the second's is `CM089191.1:31,430,910`. The hover label reports the hg38 position. The [projection check](reproduce.md#verify-the-selected-base) gives the two contig positions.

![The first HG00438#1 marker reads 31,502,371, substitution, G to A.](img/Release2.png)

Try zooming in once with **+1** in the main browser. The linked interval becomes `chr6:31502801-31504400`. The first marker falls outside that window. Click **Go to MICB** in the panel to return.

## 4. Explain the length difference

Why is the first path two bases shorter than hg38 despite having an insertion? Open [changes.tsv](data/changes.tsv) and filter for release `2` and `HG00438#1`. For each row, subtract the length of `ref` from the length of `alt`. A dash means zero bases.

<details>
<summary>Check your calculation</summary>

Eleven single-base substitutions leave the length unchanged. The insertion of T adds one base. Replacing C with TT adds one more. Deleting TGAT removes four. The projected span is 3,200 + 1 + 1 − 4 = **3,198 bp**. For the second path, an insertion and a replacement add one base each, yielding **3,202 bp**.

The [interval table](data/intervals.tsv) gives the measured spans for both releases. Run `python3 data/check.py` from this repository to check all four calculations.

</details>

## 5. Compare the same locus across graph releases

Choose **Change graph → Try HPRC release 1 → MICB** or [open the release 1 comparison][release1]. Select **Variants** and inspect the first purple arc again. This small example comes with the browser. It also works if the remote graph is unavailable.

![In release 1 the same substitution appears on the first path. Both contig names and orientations have changed.](img/Release1.png)

The first substitution still reads **G → A** at the same hg38 base. Both donor contigs now show **−**. In release 1 the first path uses `JAHBCB010000040.1`, and the plot shows the sequence in reference orientation. A reverse-oriented segment by itself does not establish an inversion. Always record the graph release, reference, sample, haplotype and contig before comparing coordinates across datasets.

The plotted events describe sequence differences between selected graph paths. Their boundaries can depend on the graph. A missing or partially mapped segment cannot establish a sequence match, and two paths cannot establish population frequencies.

To test all bases, [reconstruct the donor sequences and compare them with NCBI](reproduce.md#check-the-donor-sequences-against-ncbi).

## 6. Try a graph and index from disk

Download this repository with **Code → Download ZIP**, then extract it. The [example](example/) folder contains a small release 1 graph and a separate compact index. Together they occupy 220 KiB.

1. Keep hg38 at `chr6:31502001-31505200`. Choose **Change graph → Open file**.
2. Select **both** `micb-kir3dl1.gbz.db` and `micb-kir3dl1.pathindex.db` in the same dialog.
3. Choose **GRCh38#0 → Link to hg38**. Check for **Graph 6018b8b98cd5 · Index v2**. The two rows should match step 5.

![The reference chooser links the GRCh38#0 path in the local graph to hg38.](img/Reference.png)

[Build the index yourself](reproduce.md#rebuild-the-small-example) with [gbz-pathindex](https://github.com/twlab/gbz-pathindex), or [inspect the exact data sources and checksums](data/inputs.json).

## Follow the insertion boundary

[Try the separate MICB insertion exercise](boundaries.md). Return to HPRC release 2 for this comparison. The [insertion][insertion] is in a different 500 bp window. Compare the [scored sites](data/micb-scored.tsv) with the [sequence-only export](data/micb-boundaries.tsv) to see how the browser treats measured zero and missing data.

## Troubleshooting

| Symptom | What to try |
| --- | --- |
| The release 2 shortcut is missing | Choose the built-in hg38 assembly and leave Region Set View. Confirm your Full build includes the shortcut. |
| The panel shows a coverage or zoom message | Return to **Go to MICB** for release 2 or **MICB** for the bundled example. Use a single covered interval of at most 150 kb. |
| A hosted graph fails to open | Check the [hosting and version requirements](reproduce.md#use-a-hosted-pair). Keep graph and index versions together. Try the local pair in step 6. |
| I want to revisit a graph | Use **Share view** to copy the full link for a built-in example. The browser consumes the part after `#` on opening. For local files, keep the pair and select them again. |

## License

This tutorial, its scripts and original examples are available under the [MIT License](LICENSE.txt). The bundled GBZ-base graph retains the [upstream MIT notice](example/LICENSE.txt) from Jouni Sirén and contributors. See [data and software credits](reproduce.md#data-and-software-credits) for the browser and external datasets.

[Browser source](https://github.com/twlab/eg3) · [GBZ-base](https://github.com/jltsiren/gbz-base) · [Provenance and reproducibility](reproduce.md) · [Earlier 3D tutorial](https://github.com/lidaof/eg-3d-demo)

[micb]: https://epigenomegateway.wustl.edu/browser/?genome=hg38&position=chr6%3A31502001-31505200#pangenome=1.eyJncmFwaCI6ImhwcmMtMi4xIiwiYXNzZW1ibHkiOiJoZzM4IiwicG9zaXRpb24iOiJjaHI2OjMxNTAyMDAxLTMxNTA1MjAwIiwibGFuZXMiOlsiSEcwMDQzOCMxIiwiSEcwMDQzOCMyIl0sIm1vZGUiOiJsaW5lYXIiLCJsYXllcnMiOltdLCJ0cmFja3MiOltdfQ
[insertion]: https://epigenomegateway.wustl.edu/browser/?genome=hg38&position=chr6%3A31498401-31498900#pangenome=1.eyJncmFwaCI6ImhwcmMtMi4xIiwiYXNzZW1ibHkiOiJoZzM4IiwicG9zaXRpb24iOiJjaHI2OjMxNDk4NDAxLTMxNDk4OTAwIiwibGFuZXMiOlsiSEcwMDQzOCMxIiwiSEcwMDQzOCMyIl0sIndhbGsiOnsic3RhcnQiOjMxNDk4NjMxLCJlbmQiOjMxNDk4NjMxfSwibW9kZSI6IndhbGtzIiwib3ZlcmxheSI6dHJ1ZSwibGF5ZXJzIjpbXSwidHJhY2tzIjpbXX0
[pin]: https://epigenomegateway.wustl.edu/browser/?genome=hg38&position=chr6%3A31498401-31498900#pangenome=1.eyJncmFwaCI6ImhwcmMtMi4xIiwiYXNzZW1ibHkiOiJoZzM4IiwicG9zaXRpb24iOiJjaHI2OjMxNDk4NDAxLTMxNDk4OTAwIiwibGFuZXMiOlsiSEcwMDQzOCMxIiwiSEcwMDQzOCMyIl0sImNwZyI6eyJyb3ciOjAsImtleSI6MzE0OTg3NTV9LCJtb2RlIjoiZXBpZ2Vub21lIiwib3ZlcmxheSI6dHJ1ZSwibGF5ZXJzIjpbXSwidHJhY2tzIjpbXX0
[ptprn2]: https://epigenomegateway.wustl.edu/browser/?genome=hg38&position=chr7%3A157557784-157558383#pangenome=1.eyJncmFwaCI6ImhwcmMtMi4xIiwiYXNzZW1ibHkiOiJoZzM4IiwicG9zaXRpb24iOiJjaHI3OjE1NzU1Nzc4NC0xNTc1NTgzODMiLCJsYW5lcyI6WyJIRzAwNDM4IzIiLCJIRzAwNDM4IzEiXSwiY3BnIjp7InJvdyI6MCwia2V5IjoxNTc1NTgxNTh9LCJtb2RlIjoiZXBpZ2Vub21lIiwib3ZlcmxheSI6dHJ1ZSwibGF5ZXJzIjpbXSwidHJhY2tzIjpbXX0
[minus5]: https://epigenomegateway.wustl.edu/browser/?genome=hg38&position=chr5%3A3994781-3995380#pangenome=1.eyJncmFwaCI6ImhwcmMtMi4xIiwiYXNzZW1ibHkiOiJoZzM4IiwicG9zaXRpb24iOiJjaHI1OjM5OTQ3ODEtMzk5NTM4MCIsImxhbmVzIjpbIkhHMDA2MjEjMSIsIkhHMDA2MjEjMiJdLCJjcGciOnsicm93IjowLCJrZXkiOjM5OTUwNzR9LCJtb2RlIjoiZXBpZ2Vub21lIiwib3ZlcmxheSI6dHJ1ZSwibGF5ZXJzIjpbXSwidHJhY2tzIjpbXX0
[sva]: https://epigenomegateway.wustl.edu/browser/?genome=hg38&position=chr20%3A5287271-5288270#pangenome=1.eyJncmFwaCI6ImhwcmMtMi4xIiwiYXNzZW1ibHkiOiJoZzM4IiwicG9zaXRpb24iOiJjaHIyMDo1Mjg3MjcxLTUyODgyNzAiLCJsYW5lcyI6WyJIRzA0MTYwIzEiLCJIRzAwNDM4IzEiXSwiY3BnIjp7InJvdyI6MCwia2V5IjoiMTEwMjU2MTkxKzo2LzExMDI1NjE5MSs6NyJ9LCJtb2RlIjoiZXBpZ2Vub21lIiwib3ZlcmxheSI6dHJ1ZSwibGF5ZXJzIjpbXSwidHJhY2tzIjpbXX0
[tube]: https://epigenomegateway.wustl.edu/browser/?genome=hg38&position=chr6%3A31502001-31505200#pangenome=1.eyJncmFwaCI6ImhwcmMtMi4xIiwiYXNzZW1ibHkiOiJoZzM4IiwicG9zaXRpb24iOiJjaHI2OjMxNTAyMDAxLTMxNTA1MjAwIiwibGFuZXMiOlsiSEcwMDQzOCMxIiwiSEcwMDQzOCMyIl0sIm1vZGUiOiJ0dWJlIiwib3ZlcmxheSI6ZmFsc2UsImxheWVycyI6W10sInRyYWNrcyI6W119
[variants]: https://epigenomegateway.wustl.edu/browser/?genome=hg38&position=chr6%3A31502001-31505200#pangenome=1.eyJncmFwaCI6ImhwcmMtMi4xIiwiYXNzZW1ibHkiOiJoZzM4IiwicG9zaXRpb24iOiJjaHI2OjMxNTAyMDAxLTMxNTA1MjAwIiwibGFuZXMiOlsiSEcwMDQzOCMxIiwiSEcwMDQzOCMyIl0sIm1vZGUiOiJ2YXJpYW50cyIsIm92ZXJsYXkiOmZhbHNlLCJsYXllcnMiOltdLCJ0cmFja3MiOltdfQ
[release1]: https://epigenomegateway.wustl.edu/browser/?genome=hg38&position=chr6%3A31502001-31505200#pangenome=1.eyJncmFwaCI6ImV4YW1wbGUtMSIsImFzc2VtYmx5IjoiaGczOCIsInBvc2l0aW9uIjoiY2hyNjozMTUwMjAwMS0zMTUwNTIwMCIsImxhbmVzIjpbIkhHMDA0MzgjMSIsIkhHMDA0MzgjMiJdLCJtb2RlIjoidmFyaWFudHMiLCJvdmVybGF5IjpmYWxzZSwibGF5ZXJzIjpbXSwidHJhY2tzIjpbXX0

# Explore the figures in the WashU Epigenome Browser

[First walkthrough](README.md) · [Figures and tables](#figures-and-tables) · [Video lessons](videos/) · [Run Full locally](reproduce.md#run-the-tested-browser)

Choose a question to open the corresponding hg38 window in **Full**. The links load public data without an account. The browser reads the graph and measurements on demand. If the first load takes a moment, wait for the donor labels and scores to appear.

| Question | Open in the browser |
| --- | --- |
| Which haplotype carries a G → A substitution? | [MICB in Linear][micb] · [Tube][tube] · [Variants][variants] |
| What does the graph add to a pairwise alignment? | [GenomeAlign][genomealign] · [Graph at the same reference CpG][junction] |
| Can the mean change while the CpG count stays at 15? | [MICB insertion in Walks][insertion] |
| Where do other assays map on the same paths? | [5mC and accessibility][signals] · [Two Fiber-seq platforms][accessibility] · [Kinnex RNA][rna] |
| How do methylation levels compare at a site flanking an Alu? | [PTPRN2 at +76][ptprn2] · [Chr5 at −5][minus5] · [Chr5 at +125][plus125] |
| How do two paths share a CpG with no hg38 coordinate? | [Chr20 SVA][sva] |

## MICB

[Open Linear][micb] at `chr6:31502001-31505200`. In [Variants][variants], hover over the first purple arc on HG00438#1. It reads **31,502,371 · substitution · G → A**. HG00438#2 retains G. Compare [release 1][release1] at the same reference position. The donor contigs and their orientations change. The base in reference orientation agrees.

[Lesson 1 · Navigation](videos/lesson-1.md) · [Lesson 2 · Substitution](videos/lesson-2.md) · [Step-by-step comparison](README.md#3-follow-a-difference-through-two-views)

## MICB insertion

The next views use a nearby 500 bp window, `chr6:31498401-31498900`. The paths belong to the same donor, HG00438. Haplotype 1 carries the 178 bp insertion.

**Figure 1a.** [Open Tube with signals][signals]. The teal path carries 15 CpGs inside the insertion. The brown rows show ONT Fiber-seq accessibility. [Open Epigenome][epigenome] to see the inserted sequence on the donor axis, or [jump to the shared CpG at 31,498,756][pin]. The first path reads 57.14% and the second 65%, a difference of −7.86 percentage points (pp).

![Tube view with 5mC and Fiber-seq on each side of the two paths at MICB.](img/Signals.png)

**Figure 1b.** [Open GenomeAlign][genomealign]. Look for **0 bp** above **178 bp** in HG00438#1. To keep those tracks visible, choose **Apps → Pangenome → Open HPRC v2.1 → Epigenome** in the same tab. The two displays use different scales. Use the coordinates to compare them.

<details>
<summary>Show both views and trace one reassigned site</summary>

![Pairwise alignments and methylation tracks above the graph panel at the same hg38 window.](img/GenomeAlign.png)

[Open the graph at hg38 chr6:31,498,624][junction]. On HG00438#1, follow the pin to cytosine 31,450,339 on `CM089172.1` (0%). The [pairwise projection](https://github.com/twlab/eg-pangenome-analysis/blob/v1.0.0/figures/figure-1/input/placement.tsv) assigns that reference site to 31,450,517 (15.62%) on the same contig. The graph pin compares haplotypes. To compare alignments, stay on HG00438#1 and look up `31498624` in both reference columns of the table.

The pairwise gap starts 38 bp earlier than the graph gap. The [Figure 1 script][f1] finds four changed assignments among 29 shared reference CpGs. This count comes from the recorded alignments. The slider below tests a different question.

</details>

**Figure 1c.** [Open Walks][insertion] → **Count walks → Boundaries**. Select **HG00438#1 · 178 bp**. Compare **0** with **−8**. Two sites leave and two enter. Both intervals contain 15 CpGs, yet the mean changes from **6.97% to 4.78%**. The link restores the insertion boundary. Choose **Export boundary CpGs** to save the exact shift and scores. [Work through the calculation](boundaries.md).

[Lesson 3 · Paired CpGs](videos/lesson-3.md) · [4 · Boundaries](videos/lesson-4.md) · [5 · Walk support](videos/lesson-5.md) · [6 · Heatmap](videos/lesson-6.md) · [7 · Share a pin](videos/lesson-7.md)

## Transposable elements

In **Epigenome**, the reported difference is the upper row minus the lower row. Read the **Pinned** reference coordinate to check which site you opened. Positions in the display are one-based. A measured zero counts as a measurement.

| Live example | Upper row | Lower row | Difference |
| --- | --- | --- | ---: |
| [PTPRN2 · AluYb8 · chr7:157,558,159][ptprn2] | HG00438#2 · 87.1% | HG00438#1 · 50% | +37.1 pp |
| [Chr5 · AluYa5 · chr5:3,995,075][minus5] | HG00621#1 · 88% | HG00621#2 · 60% | +28 pp |
| [Chr5 · AluYa5 · chr5:3,995,205][plus125] | HG00621#1 · 50% | HG00621#2 · 33.33% | +16.67 pp |
| [Chr20 · SVA · shared graph CpG][sva] | HG04160#1 · 90% | HG00438#1 · 89.47% | +0.53 pp |

**Figure 2.** Each Alu example compares two haplotypes of one person. The upper path carries the insertion. The pins show individual observations. The [cohort analysis][f2] uses 106 donors at PTPRN2 and 80 on chromosome 5, with 40 in common. Linked variants can also contribute to differences between haplotypes.

![PTPRN2 with the 335 bp AluYb8 insertion and a shared CpG pinned downstream on both haplotypes.](img/PTPRN2.png)

<details>
<summary>Check the two chromosome 5 pins</summary>

![HG00621 at the −5 site with the 324 bp AluYa5 insertion on the upper path.](img/AluYa5.png)

Check **Ref 3,995,075** for the −5 site. The **chr5 · AluYa5** shortcut selects the +125 site at **3,995,205**. Use the two links in the table to compare them.

</details>

**Figure S6.** The [SVA example][sva] compares **two donors**. The same graph CpG sits at zero-based offset 885 in a 1,580 bp insertion and 925 in a 1,620 bp insertion. Offset 885 on the longer path is a different CpG. The pin follows the graph bases and reads **Native only · Shared graph CpG**. The [matching audit](https://github.com/twlab/eg-pangenome-analysis/tree/v1.0.0/analyses/sva-links/) tests all 82 shared sites.

![The SVA pin connects native cytosines 5,366,484 and 5,364,320 across a 40 bp shift.](img/SVA.png)

## Figures and tables

The links below open the **v1.0.0 analysis** folders. Each contains the inputs, instructions and `run.py`. Live examples illustrate individual observations. Use the archived inputs for exact counts, cohort estimates and timing results. The browser and public data sources can change independently.

| Figure | What to inspect or reproduce | Supplementary tables and related data |
| --- | --- | --- |
| [1a–c][f1] | [Signals][signals], [pairwise alignment][genomealign] and [boundary shifts][insertion] at MICB | [11 · Site membership][t11] |
| [1d][f1] | Alternative placements at 88 other selected loci, excluding MICB | [12 · Boundary sensitivity][t12] |
| [2][f2] | [PTPRN2][ptprn2] and [chromosome 5][minus5] in individual donors and the cohort | [8 · Regional differences][t8] · [9 · Browser checks][t9] |
| [S1][fs1] | Prediction across insertion lengths, sample selection and invariant sites | [1 · Prediction][t1] · [3 · Availability][t3] · [13 · Restricted sites][t13] |
| [S2][fs2] | [ONT and PacBio Fiber-seq][accessibility] at MICB on HG01358#1 and HG02559#2 | [4 · Accessibility][t4] |
| [S3][fs3] | [Kinnex RNA][rna] at MICB. The recorded minus-strand signal overlaps the insertion on HG01358#1. HG00438#1 has no overlapping record. | [5 · RNA by insertion length][t5] |
| [S4][fs4] | Recorded graph requests and timings across three windows | [6 · MICB requests][t6] |
| [S5][fs5] | Within-path comparison of two AluYb8 copies on chromosome 6 | [Input pairs](https://github.com/twlab/eg-pangenome-analysis/blob/v1.0.0/figures/figure-s5/input/paired.tsv) |
| [S6][fs6] | [Shared graph CpGs across the SVA][sva] | [Observed links](https://github.com/twlab/eg-pangenome-analysis/blob/v1.0.0/analyses/sva-links/input/observed.tsv) |
| [S7][fs7] | [PTPRN2 AluYb8][ptprn2] and the +76 site | [2 · Accession lookup][t2] |
| [S8][fs8] | Regional differences at eight Alu loci | [7 · Initial six loci][t7] · [8 · Regional differences][t8] |
| [S9][fs9] | Sensitivity to omitting −5 in 16 additional donors | [Chromosome 5 replay](https://github.com/twlab/eg-pangenome-analysis/tree/v1.0.0/analyses/chr5-replay/) |
| [S10][fs10] | Graph and pairwise CpG assignments across 44 windows | [Figure 1 example][junction] |
| Tool comparison | Tasks and versions evaluated in four browser configurations | [10 · Tested tools][t10] |

[Download the analysis release](https://github.com/twlab/eg-pangenome-analysis/releases/tag/v1.0.0). From its extracted root, use Python 3.11 to verify the data and repeat the boundary and site checks.

```sh
python3 run.py --verify
python3 run.py table-11 table-12 sva-links chr5-replay
```

For graphics, follow the [installation instructions](https://github.com/twlab/eg-pangenome-analysis/tree/v1.0.0#reproduce-the-results) and run `python3 run.py figure-1 figure-2`. Use **Share view** in the graph panel to copy a complete link, including its `#pangenome=` fragment.

[accessibility]: https://epigenomegateway.wustl.edu/browser/?genome=hg38&position=chr6%3A31498401-31498900#pangenome=1.eyJncmFwaCI6ImhwcmMtMi4xIiwiYXNzZW1ibHkiOiJoZzM4IiwicG9zaXRpb24iOiJjaHI2OjMxNDk4NDAxLTMxNDk4OTAwIiwibGFuZXMiOlsiSEcwMTM1OCMxIiwiSEcwMjU1OSMyIl0sIm1vZGUiOiJlcGlnZW5vbWUiLCJvdmVybGF5Ijp0cnVlLCJsYXllcnMiOlsib250IiwicGFjYmlvIl0sInRyYWNrcyI6W119
[epigenome]: https://epigenomegateway.wustl.edu/browser/?genome=hg38&position=chr6%3A31498401-31498900#pangenome=1.eyJncmFwaCI6ImhwcmMtMi4xIiwiYXNzZW1ibHkiOiJoZzM4IiwicG9zaXRpb24iOiJjaHI2OjMxNDk4NDAxLTMxNDk4OTAwIiwibGFuZXMiOlsiSEcwMDQzOCMxIiwiSEcwMDQzOCMyIl0sIm1vZGUiOiJlcGlnZW5vbWUiLCJvdmVybGF5Ijp0cnVlLCJsYXllcnMiOltdLCJ0cmFja3MiOltdfQ
[genomealign]: https://epigenomegateway.wustl.edu/browser/?genome=hg38&position=chr6%3A31498401-31498900&noDefaultTracks=1&hub=https%3A%2F%2Fepgg.github.io%2Fdownloads%2Fpangenome%2Fmicb-genomealign.json
[insertion]: https://epigenomegateway.wustl.edu/browser/?genome=hg38&position=chr6%3A31498401-31498900#pangenome=1.eyJncmFwaCI6ImhwcmMtMi4xIiwiYXNzZW1ibHkiOiJoZzM4IiwicG9zaXRpb24iOiJjaHI2OjMxNDk4NDAxLTMxNDk4OTAwIiwibGFuZXMiOlsiSEcwMDQzOCMxIiwiSEcwMDQzOCMyIl0sIndhbGsiOnsic3RhcnQiOjMxNDk4NjMxLCJlbmQiOjMxNDk4NjMxfSwibW9kZSI6IndhbGtzIiwib3ZlcmxheSI6dHJ1ZSwibGF5ZXJzIjpbXSwidHJhY2tzIjpbXX0
[junction]: https://epigenomegateway.wustl.edu/browser/?genome=hg38&position=chr6%3A31498401-31498900#pangenome=1.eyJncmFwaCI6ImhwcmMtMi4xIiwiYXNzZW1ibHkiOiJoZzM4IiwicG9zaXRpb24iOiJjaHI2OjMxNDk4NDAxLTMxNDk4OTAwIiwibGFuZXMiOlsiSEcwMDQzOCMxIiwiSEcwMDQzOCMyIl0sImNwZyI6eyJyb3ciOjAsImtleSI6MzE0OTg2MjN9LCJtb2RlIjoiZXBpZ2Vub21lIiwib3ZlcmxheSI6dHJ1ZSwibGF5ZXJzIjpbXSwidHJhY2tzIjpbXX0
[micb]: https://epigenomegateway.wustl.edu/browser/?genome=hg38&position=chr6%3A31502001-31505200#pangenome=1.eyJncmFwaCI6ImhwcmMtMi4xIiwiYXNzZW1ibHkiOiJoZzM4IiwicG9zaXRpb24iOiJjaHI2OjMxNTAyMDAxLTMxNTA1MjAwIiwibGFuZXMiOlsiSEcwMDQzOCMxIiwiSEcwMDQzOCMyIl0sIm1vZGUiOiJsaW5lYXIiLCJsYXllcnMiOltdLCJ0cmFja3MiOltdfQ
[minus5]: https://epigenomegateway.wustl.edu/browser/?genome=hg38&position=chr5%3A3994781-3995380#pangenome=1.eyJncmFwaCI6ImhwcmMtMi4xIiwiYXNzZW1ibHkiOiJoZzM4IiwicG9zaXRpb24iOiJjaHI1OjM5OTQ3ODEtMzk5NTM4MCIsImxhbmVzIjpbIkhHMDA2MjEjMSIsIkhHMDA2MjEjMiJdLCJjcGciOnsicm93IjowLCJrZXkiOjM5OTUwNzR9LCJtb2RlIjoiZXBpZ2Vub21lIiwib3ZlcmxheSI6dHJ1ZSwibGF5ZXJzIjpbXSwidHJhY2tzIjpbXX0
[pin]: https://epigenomegateway.wustl.edu/browser/?genome=hg38&position=chr6%3A31498401-31498900#pangenome=1.eyJncmFwaCI6ImhwcmMtMi4xIiwiYXNzZW1ibHkiOiJoZzM4IiwicG9zaXRpb24iOiJjaHI2OjMxNDk4NDAxLTMxNDk4OTAwIiwibGFuZXMiOlsiSEcwMDQzOCMxIiwiSEcwMDQzOCMyIl0sImNwZyI6eyJyb3ciOjAsImtleSI6MzE0OTg3NTV9LCJtb2RlIjoiZXBpZ2Vub21lIiwib3ZlcmxheSI6dHJ1ZSwibGF5ZXJzIjpbXSwidHJhY2tzIjpbXX0
[plus125]: https://epigenomegateway.wustl.edu/browser/?genome=hg38&position=chr5%3A3994781-3995380#pangenome=1.eyJncmFwaCI6ImhwcmMtMi4xIiwiYXNzZW1ibHkiOiJoZzM4IiwicG9zaXRpb24iOiJjaHI1OjM5OTQ3ODEtMzk5NTM4MCIsImxhbmVzIjpbIkhHMDA2MjEjMSIsIkhHMDA2MjEjMiJdLCJjcGciOnsicm93IjowLCJrZXkiOjM5OTUyMDR9LCJtb2RlIjoiZXBpZ2Vub21lIiwib3ZlcmxheSI6dHJ1ZSwibGF5ZXJzIjpbXSwidHJhY2tzIjpbXX0
[ptprn2]: https://epigenomegateway.wustl.edu/browser/?genome=hg38&position=chr7%3A157557784-157558383#pangenome=1.eyJncmFwaCI6ImhwcmMtMi4xIiwiYXNzZW1ibHkiOiJoZzM4IiwicG9zaXRpb24iOiJjaHI3OjE1NzU1Nzc4NC0xNTc1NTgzODMiLCJsYW5lcyI6WyJIRzAwNDM4IzIiLCJIRzAwNDM4IzEiXSwiY3BnIjp7InJvdyI6MCwia2V5IjoxNTc1NTgxNTh9LCJtb2RlIjoiZXBpZ2Vub21lIiwib3ZlcmxheSI6dHJ1ZSwibGF5ZXJzIjpbXSwidHJhY2tzIjpbXX0
[release1]: https://epigenomegateway.wustl.edu/browser/?genome=hg38&position=chr6%3A31502001-31505200#pangenome=1.eyJncmFwaCI6ImV4YW1wbGUtMSIsImFzc2VtYmx5IjoiaGczOCIsInBvc2l0aW9uIjoiY2hyNjozMTUwMjAwMS0zMTUwNTIwMCIsImxhbmVzIjpbIkhHMDA0MzgjMSIsIkhHMDA0MzgjMiJdLCJtb2RlIjoidmFyaWFudHMiLCJvdmVybGF5IjpmYWxzZSwibGF5ZXJzIjpbXSwidHJhY2tzIjpbXX0
[rna]: https://epigenomegateway.wustl.edu/browser/?genome=hg38&position=chr6%3A31498401-31498900#pangenome=1.eyJncmFwaCI6ImhwcmMtMi4xIiwiYXNzZW1ibHkiOiJoZzM4IiwicG9zaXRpb24iOiJjaHI2OjMxNDk4NDAxLTMxNDk4OTAwIiwibGFuZXMiOlsiSEcwMTM1OCMxIiwiSEcwMDQzOCMxIl0sIm1vZGUiOiJlcGlnZW5vbWUiLCJvdmVybGF5Ijp0cnVlLCJsYXllcnMiOlsicm5hIl0sInRyYWNrcyI6W119
[signals]: https://epigenomegateway.wustl.edu/browser/?genome=hg38&position=chr6%3A31498401-31498900#pangenome=1.eyJncmFwaCI6ImhwcmMtMi4xIiwiYXNzZW1ibHkiOiJoZzM4IiwicG9zaXRpb24iOiJjaHI2OjMxNDk4NDAxLTMxNDk4OTAwIiwibGFuZXMiOlsiSEcwMDQzOCMxIiwiSEcwMDQzOCMyIl0sIm1vZGUiOiJ0dWJlIiwib3ZlcmxheSI6dHJ1ZSwibGF5ZXJzIjpbIm9udCJdLCJ0cmFja3MiOltdfQ
[sva]: https://epigenomegateway.wustl.edu/browser/?genome=hg38&position=chr20%3A5287271-5288270#pangenome=1.eyJncmFwaCI6ImhwcmMtMi4xIiwiYXNzZW1ibHkiOiJoZzM4IiwicG9zaXRpb24iOiJjaHIyMDo1Mjg3MjcxLTUyODgyNzAiLCJsYW5lcyI6WyJIRzA0MTYwIzEiLCJIRzAwNDM4IzEiXSwiY3BnIjp7InJvdyI6MCwia2V5IjoiMTEwMjU2MTkxKzo2LzExMDI1NjE5MSs6NyJ9LCJtb2RlIjoiZXBpZ2Vub21lIiwib3ZlcmxheSI6dHJ1ZSwibGF5ZXJzIjpbXSwidHJhY2tzIjpbXX0
[tube]: https://epigenomegateway.wustl.edu/browser/?genome=hg38&position=chr6%3A31502001-31505200#pangenome=1.eyJncmFwaCI6ImhwcmMtMi4xIiwiYXNzZW1ibHkiOiJoZzM4IiwicG9zaXRpb24iOiJjaHI2OjMxNTAyMDAxLTMxNTA1MjAwIiwibGFuZXMiOlsiSEcwMDQzOCMxIiwiSEcwMDQzOCMyIl0sIm1vZGUiOiJ0dWJlIiwib3ZlcmxheSI6ZmFsc2UsImxheWVycyI6W10sInRyYWNrcyI6W119
[variants]: https://epigenomegateway.wustl.edu/browser/?genome=hg38&position=chr6%3A31502001-31505200#pangenome=1.eyJncmFwaCI6ImhwcmMtMi4xIiwiYXNzZW1ibHkiOiJoZzM4IiwicG9zaXRpb24iOiJjaHI2OjMxNTAyMDAxLTMxNTA1MjAwIiwibGFuZXMiOlsiSEcwMDQzOCMxIiwiSEcwMDQzOCMyIl0sIm1vZGUiOiJ2YXJpYW50cyIsIm92ZXJsYXkiOmZhbHNlLCJsYXllcnMiOltdLCJ0cmFja3MiOltdfQ
[f1]: https://github.com/twlab/eg-pangenome-analysis/tree/v1.0.0/figures/figure-1/
[f2]: https://github.com/twlab/eg-pangenome-analysis/tree/v1.0.0/figures/figure-2/
[fs1]: https://github.com/twlab/eg-pangenome-analysis/tree/v1.0.0/figures/figure-s1/
[fs2]: https://github.com/twlab/eg-pangenome-analysis/tree/v1.0.0/figures/figure-s2/
[fs3]: https://github.com/twlab/eg-pangenome-analysis/tree/v1.0.0/figures/figure-s3/
[fs4]: https://github.com/twlab/eg-pangenome-analysis/tree/v1.0.0/figures/figure-s4/
[fs5]: https://github.com/twlab/eg-pangenome-analysis/tree/v1.0.0/figures/figure-s5/
[fs6]: https://github.com/twlab/eg-pangenome-analysis/tree/v1.0.0/figures/figure-s6/
[fs7]: https://github.com/twlab/eg-pangenome-analysis/tree/v1.0.0/figures/figure-s7/
[fs8]: https://github.com/twlab/eg-pangenome-analysis/tree/v1.0.0/figures/figure-s8/
[fs9]: https://github.com/twlab/eg-pangenome-analysis/tree/v1.0.0/figures/figure-s9/
[fs10]: https://github.com/twlab/eg-pangenome-analysis/tree/v1.0.0/figures/figure-s10/
[t1]: https://github.com/twlab/eg-pangenome-analysis/tree/v1.0.0/tables/table-01/
[t2]: https://github.com/twlab/eg-pangenome-analysis/tree/v1.0.0/tables/table-02/
[t3]: https://github.com/twlab/eg-pangenome-analysis/tree/v1.0.0/tables/table-03/
[t4]: https://github.com/twlab/eg-pangenome-analysis/tree/v1.0.0/tables/table-04/
[t5]: https://github.com/twlab/eg-pangenome-analysis/tree/v1.0.0/tables/table-05/
[t6]: https://github.com/twlab/eg-pangenome-analysis/tree/v1.0.0/tables/table-06/
[t7]: https://github.com/twlab/eg-pangenome-analysis/tree/v1.0.0/tables/table-07/
[t8]: https://github.com/twlab/eg-pangenome-analysis/tree/v1.0.0/tables/table-08/
[t9]: https://github.com/twlab/eg-pangenome-analysis/tree/v1.0.0/tables/table-09/
[t10]: https://github.com/twlab/eg-pangenome-analysis/tree/v1.0.0/tables/table-10/
[t11]: https://github.com/twlab/eg-pangenome-analysis/tree/v1.0.0/tables/table-11/
[t12]: https://github.com/twlab/eg-pangenome-analysis/tree/v1.0.0/tables/table-12/
[t13]: https://github.com/twlab/eg-pangenome-analysis/tree/v1.0.0/tables/table-13/

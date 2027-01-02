# Pangenome video guides

[YouTube playlist](https://www.youtube.com/playlist?list=PLURp6cXW8gkc) · [Main walkthrough](../README.md) · [Scored boundary exercise](../boundaries.md#try-the-scored-example-offline)

Follow the two haplotypes of HG00438 through *MICB*. Each lesson pairs on-screen prompts with AI-generated English narration. Use the step guides to jump to a particular action and check your result.

**Watch offline.** Download the repository and open [videos/index.html](index.html) in your browser. Keep the MP4s and posters in the same folder. Use **Open this example in EG3** for the current lesson’s starting view when online. Select **English captions** below the video to read along. For other video players, each step guide links to a matching SRT file.

## Follow along in the browser

Open [Human (hg38) in the Full browser](https://epigenomegateway.wustl.edu/browser/?genome=hg38) and choose **Apps → Pangenome**. The public site includes the graph and methylation examples. In [v64.12.0](https://github.com/twlab/eg3/releases/tag/v64.12.0), you can start at either of two *MICB* windows.

- **Lessons 1–2** use [Open at MICB](../examples.md#micb) for navigation and a substitution in a 3,200 bp window.
- **Lessons 3–7** use [MICB insertion](../examples.md#micb-insertion) in a nearby 500 bp window. The step guides link to [Epigenome][epigenome] for lesson 3, [Walks][insertion] for lessons 4–6 and the [pinned CpG][pin] for lesson 7.

The recordings reach the same 500 bp window from inside the graph via **Examples → MICB insertion**. That menu opens **Epigenome** first.

| Lesson | Try it | Duration |
| --- | --- | --- |
| [1. Open and navigate MICB](https://www.youtube.com/watch?v=2Y5aTrf1rWY&list=PLURp6cXW8gkc&index=1) | Resize the panel, drag, zoom and return to the original locus. [Step guide](lesson-1.md) | 1:07 |
| [2. Find a G to A substitution](https://www.youtube.com/watch?v=k1_RM6h8TBg&list=PLURp6cXW8gkc&index=2) | Trace the first purple arc to its two native coordinates. [Step guide](lesson-2.md) | 0:56 |
| [3. Compare methylation on two haplotypes](https://www.youtube.com/watch?v=K9sVnnm_qIg&list=PLURp6cXW8gkc&index=3) | Pin a shared CpG, read both native scores and export the window. [Step guide](lesson-3.md) | 0:57 |
| [4. Test insertion boundaries with Walks](https://www.youtube.com/watch?v=M3dBtrKrhIE&list=PLURp6cXW8gkc&index=4) | Count paths and shift the insertion before exporting its CpGs. [Step guide](lesson-4.md) | 1:11 |
| [5. Count support for a graph walk](https://www.youtube.com/watch?v=GaKUXsaRk0E&list=PLURp6cXW8gkc&index=5) | Compare the number of paths through one node with the number that follow the entire walk. [Step guide](lesson-5.md) | 0:47 |
| [6. Read the methylation heatmap](https://www.youtube.com/watch?v=avNT6DJa6YI&list=PLURp6cXW8gkc&index=6) | Distinguish a measured zero from an unloaded score and an absent CpG, then export the matrix. [Step guide](lesson-6.md) | 0:48 |
| [7. Share a pinned CpG and export a figure](https://www.youtube.com/watch?v=T1jBEpO8DWM&list=PLURp6cXW8gkc&index=7) | Copy a link to a shared CpG and save the figure and its measurements. [Step guide](lesson-7.md) | 0:48 |

## Recording notes

These recordings use the [Full source revision](https://github.com/twlab/eg3/tree/48157de0fb082c424ac5072df1a84a0a91e732b7), the HPRC v2.1 GRCh38 graph, the matching WashU path index and saved public ONT data. The browser runs locally with only the ruler above the panel. The videos zoom into selected controls and shorten waits. CAT transcripts were not loaded. A missing CAT annotation does not mean the methylation track failed.

In the 500 bp window, HG00438#1 has a 178 bp insertion. Scores use each donor contig’s cytosine positions. Only compare paired CpGs. Query results can change when upstream tracks are updated.

[Data sources](https://github.com/twlab/eg-pangenome-analysis/blob/v1.0.0/SOURCES.md) · [Reproduce Figure 1](https://github.com/twlab/eg-pangenome-analysis/tree/v1.0.0/figures/figure-1)

[epigenome]: https://epigenomegateway.wustl.edu/browser/?genome=hg38&position=chr6%3A31498401-31498900#pangenome=1.eyJncmFwaCI6ImhwcmMtMi4xIiwiYXNzZW1ibHkiOiJoZzM4IiwicG9zaXRpb24iOiJjaHI2OjMxNDk4NDAxLTMxNDk4OTAwIiwibGFuZXMiOlsiSEcwMDQzOCMxIiwiSEcwMDQzOCMyIl0sIm1vZGUiOiJlcGlnZW5vbWUiLCJvdmVybGF5Ijp0cnVlLCJsYXllcnMiOltdLCJ0cmFja3MiOltdfQ
[insertion]: https://epigenomegateway.wustl.edu/browser/?genome=hg38&position=chr6%3A31498401-31498900#pangenome=1.eyJncmFwaCI6ImhwcmMtMi4xIiwiYXNzZW1ibHkiOiJoZzM4IiwicG9zaXRpb24iOiJjaHI2OjMxNDk4NDAxLTMxNDk4OTAwIiwibGFuZXMiOlsiSEcwMDQzOCMxIiwiSEcwMDQzOCMyIl0sIndhbGsiOnsic3RhcnQiOjMxNDk4NjMxLCJlbmQiOjMxNDk4NjMxfSwibW9kZSI6IndhbGtzIiwib3ZlcmxheSI6dHJ1ZSwibGF5ZXJzIjpbXSwidHJhY2tzIjpbXX0
[pin]: https://epigenomegateway.wustl.edu/browser/?genome=hg38&position=chr6%3A31498401-31498900#pangenome=1.eyJncmFwaCI6ImhwcmMtMi4xIiwiYXNzZW1ibHkiOiJoZzM4IiwicG9zaXRpb24iOiJjaHI2OjMxNDk4NDAxLTMxNDk4OTAwIiwibGFuZXMiOlsiSEcwMDQzOCMxIiwiSEcwMDQzOCMyIl0sImNwZyI6eyJyb3ciOjAsImtleSI6MzE0OTg3NTV9LCJtb2RlIjoiZXBpZ2Vub21lIiwib3ZlcmxheSI6dHJ1ZSwibGF5ZXJzIjpbXSwidHJhY2tzIjpbXX0

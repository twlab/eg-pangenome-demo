# Pangenome video guides

[YouTube playlist](https://www.youtube.com/playlist?list=PLURp6cXW8gkc) · [Main walkthrough](../README.md) · [Boundary exercise](../boundaries.md)

Follow the two haplotypes of HG00438 through *MICB*. Each lesson pairs on-screen prompts with AI-generated English narration. Use the step guides to jump to a particular action and check your result.

**Watch offline.** Download the repository and open [videos/index.html](index.html) in your browser. Keep the MP4s and posters in the same folder. Select **English captions** below the video to read along. For other video players, each step guide links to a matching SRT file.

**Follow along.** Use Human (hg38) in the **Full** WashU Epigenome Browser and select **Apps → Pangenome → Open at MICB** under **HPRC release 2**.

The [build used for the videos](../boundaries.md#run-the-tested-build) includes all four lessons’ controls. If your installation lacks them, follow the build instructions there. For lessons 3 and 4, also enable the public genome catalog as described on that page. You can use the step guides, screenshots and sequence-only example even if the public tracks are unavailable.

| Lesson | Try it | Duration |
| --- | --- | --- |
| [1. Open and navigate MICB](https://www.youtube.com/watch?v=2Y5aTrf1rWY&list=PLURp6cXW8gkc&index=1) | Resize the panel, drag, zoom and return to the original locus. [Step guide](lesson-1.md) | 1:07 |
| [2. Find a G to A substitution](https://www.youtube.com/watch?v=k1_RM6h8TBg&list=PLURp6cXW8gkc&index=2) | Trace the first purple arc to its two native coordinates. [Step guide](lesson-2.md) | 0:56 |
| [3. Compare methylation on two haplotypes](https://www.youtube.com/watch?v=K9sVnnm_qIg&list=PLURp6cXW8gkc&index=3) | Pin a shared CpG, read both native scores and export the window. [Step guide](lesson-3.md) | 0:57 |
| [4. Test insertion boundaries with Walks](https://www.youtube.com/watch?v=M3dBtrKrhIE&list=PLURp6cXW8gkc&index=4) | Count paths and shift the insertion before exporting its CpGs. [Step guide](lesson-4.md) | 1:11 |

## Recording notes

These recordings use the [Full source revision](https://github.com/twlab/eg3/tree/48157de0fb082c424ac5072df1a84a0a91e732b7), the HPRC v2.1 GRCh38 graph, the matching WashU path index and saved public ONT data. The browser runs locally with only the ruler above the panel. The videos zoom into selected controls and shorten waits. CAT transcripts were not loaded. A missing CAT annotation does not mean the methylation track failed.

In the example window, HG00438#1 has a 178 bp insertion. Scores use each donor contig’s cytosine positions. Only compare paired CpGs. Query results can change when upstream tracks are updated.

[Data sources](https://github.com/twlab/eg-pangenome-analysis/blob/main/SOURCES.md) · [Reproduce Figure 1](https://github.com/twlab/eg-pangenome-analysis/tree/main/figures/figure-1)

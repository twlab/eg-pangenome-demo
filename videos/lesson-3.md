# 3. Compare methylation on two haplotypes

[![Watch Compare methylation on two haplotypes](lesson-3.png)](https://www.youtube.com/watch?v=K9sVnnm_qIg&list=PLURp6cXW8gkc&index=3)

[Play narrated video](https://www.youtube.com/watch?v=K9sVnnm_qIg&list=PLURp6cXW8gkc&index=3) · [MP4](lesson-3.mp4) · [All lessons](README.md) · [English captions (SRT)](lesson-3.srt)

**Try it live.** Open the [MICB insertion][live] in **Epigenome**. If a site is already pinned, choose **Unpin** before hovering over the insertion.

## Step guide

**[0:00](https://www.youtube.com/watch?v=K9sVnnm_qIg&list=PLURp6cXW8gkc&index=3&t=0s) Select Examples → MICB insertion**

The recording uses the **Examples** menu inside the graph. The same 500 bp window opens at hg38 `chr6:31498401-31498900`.

**[0:06](https://www.youtube.com/watch?v=K9sVnnm_qIg&list=PLURp6cXW8gkc&index=3&t=6s) Check that Epigenome is active**

Each row plots Oxford Nanopore methylation on that haplotype’s own sequence.

**[0:11](https://www.youtube.com/watch?v=K9sVnnm_qIg&list=PLURp6cXW8gkc&index=3&t=11s) Find the shaded 178 bp insertion**

The upper path contains extra DNA. Its purple sites are native to that path.

**[0:16](https://www.youtube.com/watch?v=K9sVnnm_qIg&list=PLURp6cXW8gkc&index=3&t=16s) Hover over a purple site**

Look at the readout above the two profiles.

**[0:20](https://www.youtube.com/watch?v=K9sVnnm_qIg&list=PLURp6cXW8gkc&index=3&t=20s) A measured zero can have no partner**

This site has 0% methylation on path 1. There is no matching CpG on path 2.

**[0:26](https://www.youtube.com/watch?v=K9sVnnm_qIg&list=PLURp6cXW8gkc&index=3&t=26s) Move to a blue site beyond the insertion**

Shared CpGs can be compared even when their screen positions differ.

**[0:31](https://www.youtube.com/watch?v=K9sVnnm_qIg&list=PLURp6cXW8gkc&index=3&t=31s) Click to pin the comparison**

Try the shared site at hg38 chr6:31,498,756.

**[0:35](https://www.youtube.com/watch?v=K9sVnnm_qIg&list=PLURp6cXW8gkc&index=3&t=35s) Read both native measurements**

Path 1 shows 57.14% and path 2 shows 65%. The labels give native C positions.

**[0:41](https://www.youtube.com/watch?v=K9sVnnm_qIg&list=PLURp6cXW8gkc&index=3&t=41s) Check the order of subtraction**

EG3 subtracts path 2 from path 1. The difference is −7.86 percentage points.

**[0:47](https://www.youtube.com/watch?v=K9sVnnm_qIg&list=PLURp6cXW8gkc&index=3&t=47s) Export CpGs for the whole window**

Keep the TSV for the native coordinates, measurement status and scores.

**[0:52](https://www.youtube.com/watch?v=K9sVnnm_qIg&list=PLURp6cXW8gkc&index=3&t=52s) Try another site**

Use the arrow keys to move the pin, or choose Unpin to follow the pointer.

## Check your result

At hg38 chr6:31,498,756, the cytosines on the two paths are CM089172.1:31,450,649 and CM089191.1:31,427,295. With HG00438#1 on top, the two methylation scores are 57.14% and 65%. Reversing the row order reverses the sign of the difference. An unpaired site should never produce a paired difference.

[live]: https://epigenomegateway.wustl.edu/browser/?genome=hg38&position=chr6%3A31498401-31498900#pangenome=1.eyJncmFwaCI6ImhwcmMtMi4xIiwiYXNzZW1ibHkiOiJoZzM4IiwicG9zaXRpb24iOiJjaHI2OjMxNDk4NDAxLTMxNDk4OTAwIiwibGFuZXMiOlsiSEcwMDQzOCMxIiwiSEcwMDQzOCMyIl0sIm1vZGUiOiJlcGlnZW5vbWUiLCJvdmVybGF5Ijp0cnVlLCJsYXllcnMiOltdLCJ0cmFja3MiOltdfQ

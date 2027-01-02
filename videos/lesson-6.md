# 6. Read the methylation heatmap

[![Watch Read the methylation heatmap](lesson-6.png)](https://www.youtube.com/watch?v=avNT6DJa6YI&list=PLURp6cXW8gkc&index=6)

[Play narrated video](https://www.youtube.com/watch?v=avNT6DJa6YI&list=PLURp6cXW8gkc&index=6) · [MP4](lesson-6.mp4) · [All lessons](README.md) · [English captions (SRT)](lesson-6.srt)

**Try it live.** Open the [MICB insertion][live] in **Walks**, then choose **Count walks → Methylation**. If the counts from lesson 5 are still visible, choose **Methylation** directly.

## Step guide

**[0:00](https://www.youtube.com/watch?v=avNT6DJa6YI&list=PLURp6cXW8gkc&index=6&t=0s) Open Methylation after counting walks**

The recording starts at the insertion after hg38 chr6:31,498,631. The grid groups haplotypes by their path through the graph.

**[0:05](https://www.youtube.com/watch?v=avNT6DJa6YI&list=PLURp6cXW8gkc&index=6&t=5s) Type HG00438 in Sample or phase**

Keep All walks selected to see both haplotypes.

**[0:10](https://www.youtube.com/watch?v=avNT6DJa6YI&list=PLURp6cXW8gkc&index=6&t=10s) Compare the two routes**

The insertion contains 15 CpGs. The direct route contains none.

**[0:15](https://www.youtube.com/watch?v=avNT6DJa6YI&list=PLURp6cXW8gkc&index=6&t=15s) Hover over column 3 on the first path**

The readout says Not loaded. The CpG is present, but its score has yet to load.

**[0:20](https://www.youtube.com/watch?v=avNT6DJa6YI&list=PLURp6cXW8gkc&index=6&t=20s) Choose Load 1 profile**

Only the first path has CpGs inside this insertion.

**[0:24](https://www.youtube.com/watch?v=avNT6DJa6YI&list=PLURp6cXW8gkc&index=6&t=24s) Return to column 3 on HG00438#1**

All 15 sites have measurements. Read the value above the grid.

**[0:29](https://www.youtube.com/watch?v=avNT6DJa6YI&list=PLURp6cXW8gkc&index=6&t=29s) 0.00% is a measured value**

This cytosine is at 31,450,392 on the first donor contig.

**[0:34](https://www.youtube.com/watch?v=avNT6DJa6YI&list=PLURp6cXW8gkc&index=6&t=34s) Move straight down to HG00438#2**

Keep the pointer in column 3.

**[0:38](https://www.youtube.com/watch?v=avNT6DJa6YI&list=PLURp6cXW8gkc&index=6&t=38s) No graph CpG means the pair is absent**

The second path skips this site, so there is no score to compare.

**[0:43](https://www.youtube.com/watch?v=avNT6DJa6YI&list=PLURp6cXW8gkc&index=6&t=43s) Choose Export matrix**

Two filtered paths and 15 columns give 30 data rows, each with a status.

## Check your result

The exported matrix should have 30 data rows. In column 3, HG00438#1 has a measured value of 0.00% at donor position 31,450,392. HG00438#2 skips the site and has no score. When summarizing the measurements, include the zero and leave the absent site out.

[live]: https://epigenomegateway.wustl.edu/browser/?genome=hg38&position=chr6%3A31498401-31498900#pangenome=1.eyJncmFwaCI6ImhwcmMtMi4xIiwiYXNzZW1ibHkiOiJoZzM4IiwicG9zaXRpb24iOiJjaHI2OjMxNDk4NDAxLTMxNDk4OTAwIiwibGFuZXMiOlsiSEcwMDQzOCMxIiwiSEcwMDQzOCMyIl0sIndhbGsiOnsic3RhcnQiOjMxNDk4NjMxLCJlbmQiOjMxNDk4NjMxfSwibW9kZSI6IndhbGtzIiwib3ZlcmxheSI6dHJ1ZSwibGF5ZXJzIjpbXSwidHJhY2tzIjpbXX0

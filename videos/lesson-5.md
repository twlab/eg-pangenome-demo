# 5. Count support for a graph walk

[![Watch Count support for a graph walk](lesson-5.png)](https://www.youtube.com/watch?v=GaKUXsaRk0E&list=PLURp6cXW8gkc&index=5)

[Play narrated video](https://www.youtube.com/watch?v=GaKUXsaRk0E&list=PLURp6cXW8gkc&index=5) · [MP4](lesson-5.mp4) · [All lessons](README.md) · [English captions (SRT)](lesson-5.srt)

**Try it live.** Open the [MICB insertion][live] in **Walks**. Choose **Count walks** to display the nine routes. If you just completed lesson 4, select **Walk support** to return to the grid.

## Step guide

**[0:00](https://www.youtube.com/watch?v=GaKUXsaRk0E&list=PLURp6cXW8gkc&index=5&t=0s) How many paths share this insertion?**

Check that the region is hg38 `chr6:31498401-31498900` and **Walks** is active.

**[0:05](https://www.youtube.com/watch?v=GaKUXsaRk0E&list=PLURp6cXW8gkc&index=5&t=5s) Choose Count walks**

Keep Insertion after checked at hg38 chr6:31,498,631.

**[0:10](https://www.youtube.com/watch?v=GaKUXsaRk0E&list=PLURp6cXW8gkc&index=5&t=10s) Start with the 462 spanning haplotypes**

They follow nine routes between the same two flanks. Of these paths, 97 carry extra DNA.

**[0:16](https://www.youtube.com/watch?v=GaKUXsaRk0E&list=PLURp6cXW8gkc&index=5&t=16s) Find the direct route**

HG00438#2 and 364 other paths cross the gap without adding any bases.

**[0:21](https://www.youtube.com/watch?v=GaKUXsaRk0E&list=PLURp6cXW8gkc&index=5&t=21s) Now trace HG00438#1 across the row**

Only 32 haplotypes follow this exact 178 bp route.

**[0:26](https://www.youtube.com/watch?v=GaKUXsaRk0E&list=PLURp6cXW8gkc&index=5&t=26s) Click the cell marked 3**

The number gives the length of this graph node in bases.

**[0:31](https://www.youtube.com/watch?v=GaKUXsaRk0E&list=PLURp6cXW8gkc&index=5&t=31s) Read the count above the grid**

63 of 462 haplotypes pass through this three-base node.

**[0:36](https://www.youtube.com/watch?v=GaKUXsaRk0E&list=PLURp6cXW8gkc&index=5&t=36s) Follow the highlighted column down**

Several routes share this node. Only 32 paths take the full 178 bp route.

**[0:42](https://www.youtube.com/watch?v=GaKUXsaRk0E&list=PLURp6cXW8gkc&index=5&t=42s) Choose Export walks**

The table lists each route and its support in this graph sample.

## Check your result

The nine rows account for all 462 spanning paths. Of these, 365 take the direct route and 97 carry extra sequence. The three-base node appears on 63 paths, including all 32 that follow the full HG00438#1 route. Look down the highlighted column to find the other routes that use this node.

[live]: https://epigenomegateway.wustl.edu/browser/?genome=hg38&position=chr6%3A31498401-31498900#pangenome=1.eyJncmFwaCI6ImhwcmMtMi4xIiwiYXNzZW1ibHkiOiJoZzM4IiwicG9zaXRpb24iOiJjaHI2OjMxNDk4NDAxLTMxNDk4OTAwIiwibGFuZXMiOlsiSEcwMDQzOCMxIiwiSEcwMDQzOCMyIl0sIndhbGsiOnsic3RhcnQiOjMxNDk4NjMxLCJlbmQiOjMxNDk4NjMxfSwibW9kZSI6IndhbGtzIiwib3ZlcmxheSI6dHJ1ZSwibGF5ZXJzIjpbXSwidHJhY2tzIjpbXX0

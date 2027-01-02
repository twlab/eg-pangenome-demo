# 4. Test insertion boundaries with Walks

[![Watch Test insertion boundaries with Walks](lesson-4.png)](https://www.youtube.com/watch?v=M3dBtrKrhIE&list=PLURp6cXW8gkc&index=4)

[Play narrated video](https://www.youtube.com/watch?v=M3dBtrKrhIE&list=PLURp6cXW8gkc&index=4) · [MP4](lesson-4.mp4) · [All lessons](README.md) · [English captions (SRT)](lesson-4.srt)

**[Try all 18 shifts with measured scores](../boundaries.md#try-the-scored-example-offline)** · Open the [single-file exercise](../micb.html) locally and compare the 15 CpGs at 0 and −8 bp.

**Try it live.** Open the [MICB insertion][live] in **Walks**. The starting boundary is already selected. Choose **Count walks → Boundaries** to compare placements.

## Step guide

**[0:00](https://www.youtube.com/watch?v=M3dBtrKrhIE&list=PLURp6cXW8gkc&index=4&t=0s) Can the same CpG count hide a change?**

The recording uses **Examples → MICB insertion → Walks**. The opening panel’s **MICB insertion** shortcut takes you straight to Walks.

**[0:06](https://www.youtube.com/watch?v=M3dBtrKrhIE&list=PLURp6cXW8gkc&index=4&t=6s) Check the base before the insertion**

Keep Insertion after selected at chr6:31,498,631 on hg38.

**[0:11](https://www.youtube.com/watch?v=M3dBtrKrhIE&list=PLURp6cXW8gkc&index=4&t=11s) Choose Count walks**

A walk here is the route through graph nodes between two flanks.

**[0:16](https://www.youtube.com/watch?v=M3dBtrKrhIE&list=PLURp6cXW8gkc&index=4&t=16s) Read the graph counts**

462 spanning haplotypes follow nine routes. These counts describe the graph sample.

**[0:22](https://www.youtube.com/watch?v=M3dBtrKrhIE&list=PLURp6cXW8gkc&index=4&t=22s) Open Boundaries**

Ask which CpGs fall inside the insertion on HG00438#1.

**[0:27](https://www.youtube.com/watch?v=M3dBtrKrhIE&list=PLURp6cXW8gkc&index=4&t=27s) Keep HG00438#1 · 178 bp selected**

All 18 placements leave identical DNA after the 178 bases are removed.

**[0:33](https://www.youtube.com/watch?v=M3dBtrKrhIE&list=PLURp6cXW8gkc&index=4&t=33s) Start at the graph boundary**

The interval contains 15 CpGs. Their mean methylation is 6.97%.

**[0:38](https://www.youtube.com/watch?v=M3dBtrKrhIE&list=PLURp6cXW8gkc&index=4&t=38s) Click −8 on the left**

Shift the interval eight bases to the left on the same donor sequence.

**[0:42](https://www.youtube.com/watch?v=M3dBtrKrhIE&list=PLURp6cXW8gkc&index=4&t=42s) Still 15 CpGs, now averaging 4.78%**

Two sites entered and two left. Only the membership changed.

**[0:48](https://www.youtube.com/watch?v=M3dBtrKrhIE&list=PLURp6cXW8gkc&index=4&t=48s) Export boundary CpGs at −8**

The TSV records both intervals, membership and per-site scores.

**[0:53](https://www.youtube.com/watch?v=M3dBtrKrhIE&list=PLURp6cXW8gkc&index=4&t=53s) Focus the slider and press the right arrow once**

Predict the count after moving one base to the right.

**[0:57](https://www.youtube.com/watch?v=M3dBtrKrhIE&list=PLURp6cXW8gkc&index=4&t=57s) At −7, only 14 CpGs remain inside**

Both bases of a CpG must be inside the selected interval.

**[1:02](https://www.youtube.com/watch?v=M3dBtrKrhIE&list=PLURp6cXW8gkc&index=4&t=62s) Choose Reset to graph**

Return to the placement used in the graph.

**[1:06](https://www.youtube.com/watch?v=M3dBtrKrhIE&list=PLURp6cXW8gkc&index=4&t=66s) Check sites as well as counts**

Report the boundary with the mean so others can reproduce the comparison.

## Check your result

At −8, 13 sites stay inside, two enter and two leave. At −7 the count falls to 14. [Check your export](../boundaries.md#check-the-export-offline) or [reproduce the two placements](https://github.com/twlab/eg-pangenome-analysis/tree/v1.0.0/tables/table-11).

[live]: https://epigenomegateway.wustl.edu/browser/?genome=hg38&position=chr6%3A31498401-31498900#pangenome=1.eyJncmFwaCI6ImhwcmMtMi4xIiwiYXNzZW1ibHkiOiJoZzM4IiwicG9zaXRpb24iOiJjaHI2OjMxNDk4NDAxLTMxNDk4OTAwIiwibGFuZXMiOlsiSEcwMDQzOCMxIiwiSEcwMDQzOCMyIl0sIndhbGsiOnsic3RhcnQiOjMxNDk4NjMxLCJlbmQiOjMxNDk4NjMxfSwibW9kZSI6IndhbGtzIiwib3ZlcmxheSI6dHJ1ZSwibGF5ZXJzIjpbXSwidHJhY2tzIjpbXX0

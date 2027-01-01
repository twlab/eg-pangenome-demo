# Which CpGs belong to the insertion?

**Watch [lesson 3 on paired CpGs](videos/lesson-3.md) and [lesson 4 on insertion boundaries](videos/lesson-4.md).**

Two intervals on the same DNA can each contain 15 CpGs and still disagree about **which** 15. Try it on the first haplotype of HG00438 near *MICB*.

Use the **Full** browser with [Boundaries](https://github.com/twlab/eg3/pull/304). The build pinned in the [original tutorial](README.md) predates this control. If your site lacks it, [check the example export](#check-the-export-offline) or [run the tested build](#run-the-tested-build).

## Find the insertion

1. Start in **Human (hg38) → Apps → Pangenome**. Choose **Open at MICB** under **HPRC release 2**. If a local graph is open, choose **Change graph** first.
2. Select **Examples → MICB insertion**. This moves to `chr6:31498401-31498900`, a 500 bp window upstream of the substitution in the original exercise.
3. Choose **Walks**. Keep **Insertion after** checked at `31498631` on chr6. Click **Count walks → Boundaries**.
4. Choose **HG00438#1 · 178 bp** under **Insertion path**. The second haplotype goes directly between the two flanks, so it is absent from this list.

## Move eight bases left

At **0 bp**, note the number of CpGs inside the shaded interval. Click **−8** at the left end of the slider. The dashed lines stay at the original graph boundaries. Click **Inspect 17 CpG positions** and look for **Entered** and **Left**.

![EG3 showing the shifted HG00438 path. Two filled squares on the left enter and two open squares on the right leave. This example has no methylation track.](img/Boundaries.png)

The numbers below are one-based, inclusive positions on the **donor** contig `CM089172.1`. The hg38 anchor stays fixed.

| Placement | Donor interval | CpGs inside |
| --- | --- | ---: |
| Graph | 31,450,347–31,450,524 | 15 |
| −8 bp | 31,450,339–31,450,516 | 15 |

Removing 178 bases at any start from **−8 through +9** leaves the same DNA. These are 18 possible placements of a single insertion. For a CpG to count, both its C and its G must fit.

- **Circles** mark the 13 CpGs inside at every placement.
- **Squares** mark the four that can cross a boundary. At −8, the two filled squares enter and the two hollow squares leave.
- **NA** marks missing measurements. The screenshot and sample export use a build without a genome catalog. With a verified Oxford Nanopore track, each marker shows the methylation percentage at that same donor position. A measured zero counts. EG3 reports a mean only if the selected interval contains a pair and all 17 possible sites have measurements.

From −8, focus the slider and press the right arrow key once. How many CpGs are inside now? Choose **Reset to graph** to return to zero. Changing the interval changes which positions contribute to its mean. Each site's measurement stays fixed.

## Check the export offline

Return to **−8** and select **Export boundary CpGs**. The TSV records the original and selected intervals together. **Share view** remembers the reference boundary for recounting, so keep the TSV to retain your exact comparison.

You can also use the [sequence-only export](data/micb-boundaries.tsv) from the screenshot. From the downloaded tutorial folder, run the [checker](data/check_boundaries.py) with Python 3.9 or newer. It uses only the standard library.

```sh
python3 data/check_boundaries.py data/micb-boundaries.tsv
```

Replace the second path with your own export to verify it. The checker reconstructs membership using the exported donor positions, verifies the flags and checks both means when scores are complete. It does not download or validate the underlying DNA or assay file.

<details>
<summary>Check your answer</summary>

At −8 the cytosines at 31,450,339 and 31,450,343 enter. Those at 31,450,517 and 31,450,521 leave. Moving one base right to −7 excludes the first of the two new sites, leaving **14**. In the sample export, all 17 scores are unavailable and both means are blank.

</details>

## Run the tested build

Use a fresh directory with Git, Node.js 22.16 or a newer 22.x release and Yarn Classic 1.22.22. The [tested EG3 revision](https://github.com/twlab/eg3/tree/48157de0fb082c424ac5072df1a84a0a91e732b7) is pinned separately from the original six steps.

```sh
git clone --filter=blob:none --no-checkout https://github.com/twlab/eg3.git eg3-boundaries
cd eg3-boundaries
git fetch origin refs/pull/304/head
git checkout --detach 48157de0fb082c424ac5072df1a84a0a91e732b7
yarn install --frozen-lockfile
yarn workspace eg-next build
yarn workspace eg-next preview
```

Open the printed **/browser/** URL in a desktop browser. The graph and index require network access. The default build works for the sequence comparison.

To request the optional public methylation tracks, stop the preview. In this fresh build, replace the empty object in `eg-browser/dist/config.json` with the following JSON.

```json
{
  "genomeCatalogUrl": "https://washu-track-host.s3.amazonaws.com/public/eg3/genomes/index.json"
}
```

Restart `yarn workspace eg-next preview` and reload. Rebuilding replaces this generated file. Track availability depends on the catalog and data hosts.

[Back to the original MICB exercise](README.md)

# Compare two haplotypes in the WashU Epigenome Browser

**Watch the [seven-part narrated video guide](videos/)** · [YouTube playlist](https://www.youtube.com/playlist?list=PLURp6cXW8gkc) · [Analysis scripts](https://github.com/twlab/eg-pangenome-analysis)

**Which copy of the MICB region in sample HG00438 carries an A where hg38 has a G?** Open a 3,200-base window, follow both haplotypes through a human pangenome graph, then check your answer against a second graph release.

Use the **Full** browser with **Apps → Pangenome** and the **HPRC release 2** shortcut. The [tested browser revision](https://github.com/twlab/eg3/tree/370baf58c441ed673e2f6c8b70b0eca41bc29854) has both. If your installation lacks either, [run the tested build](reproduce.md#run-the-tested-browser). You can follow the screenshots and [worked data](data/) without installing anything.

**[Try the scored MICB exercise](boundaries.md#try-the-scored-example-offline)** · Why does the mean fall from 6.97% to 4.78% when both intervals contain 15 CpGs? Download [micb.html](micb.html) with **Download raw file** and open it locally. No installation, graph download or account is needed.

## 1. Open MICB

1. Choose **Human (hg38)** in the genome picker. Use a single chromosome view.
2. Choose **Apps → Pangenome**.
3. Under **HPRC release 2 · GRCh38**, click **Open at MICB**. This jumps to `chr6:31502001-31505200` on hg38. The neighboring **Open HPRC v2.1** button keeps the current position. Save the lower **MICB** button for the release 1 exercise.

![The graph picker shows Open at MICB in the release 2 row and two smaller release 1 examples below.](img/Picker.png)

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

Select **Tube**. Follow the first upward bend in the teal path near the left edge. Which path follows the gray reference there? The curves show differences for the selected paths. Their heights do not measure event length or frequency.

![Only the teal HG00438#1 path bends at the first difference.](img/Tube.png)

Select **Variants**. Purple marks substitutions, green insertions, red deletions and orange replacements. Closely spaced markers may overlap. Hover over the leftmost purple arc in the first sample row and read the detail below the plot.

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

Choose **Change graph → Try HPRC release 1 → MICB**. Select **Variants** and inspect the first purple arc again. This small example comes with the browser. It also works if the remote graph is unavailable.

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

[Try the separate MICB insertion exercise](boundaries.md). Return to HPRC release 2 for this comparison. It uses a different window and a newer revision than steps 1–6. Compare the [scored sites](data/micb-scored.tsv) with the [sequence-only export](data/micb-boundaries.tsv) to see how the browser treats measured zero and missing data.

## Troubleshooting

| Symptom | What to try |
| --- | --- |
| The release 2 shortcut is missing | Choose the built-in hg38 assembly and leave Region Set View. Confirm your Full build includes the shortcut. |
| The panel shows a coverage or zoom message | Return to **Go to MICB** for release 2 or **MICB** for the bundled example. Use a single covered interval of at most 150 kb. |
| A hosted graph fails to open | Check the [hosting and version requirements](reproduce.md#use-a-hosted-pair). Keep graph and index versions together. Try the local pair in step 6. |
| Reopening a session loses the graph | Reopen the preset or select the files again. The tested build keeps the graph connection in the current tab. |

## License

This tutorial, its scripts and original examples are available under the [MIT License](LICENSE.txt). The bundled GBZ-base graph retains the [upstream MIT notice](example/LICENSE.txt) from Jouni Sirén and contributors. See [data and software credits](reproduce.md#data-and-software-credits) for the browser and external datasets.

[Browser source](https://github.com/twlab/eg3) · [GBZ-base](https://github.com/jltsiren/gbz-base) · [Provenance and reproducibility](reproduce.md) · [Earlier 3D tutorial](https://github.com/lidaof/eg-3d-demo)

# Reproduce the MICB comparison

[Back to the walkthrough](README.md)

## Run the tested browser

[Open MICB on the public site][micb] or choose a [live example by figure](examples.md). The screenshots in the walkthrough show **Full v64.12.0** in Chrome. Basic omits the Pangenome panel. Public graphs, indexes and signal files require network access, including when you run the browser locally.

To run the same version on your computer, download the [Full ZIP](https://github.com/twlab/eg3/releases/download/v64.12.0/eg3-browser-64.12.0-1798859820956.zip) and its [SHA-256 file](https://github.com/twlab/eg3/releases/download/v64.12.0/eg3-browser-64.12.0-1798859820956.sha256) into a new, empty directory. From that directory, verify the archive before extracting it. These macOS and Linux commands create a local configuration for public hg38 signal tracks.

```sh
shasum -a 256 -c eg3-browser-64.12.0-1798859820956.sha256 &&
unzip -q eg3-browser-64.12.0-1798859820956.zip &&
printf '%s\n' '{"genomeCatalogUrl":"https://washu-track-host.s3.amazonaws.com/public/eg3/genomes/index.json"}' > browser/config.json &&
python3 -m http.server 8000 --bind 127.0.0.1
```

Open [the local browser](http://127.0.0.1:8000/browser/) and choose **hg38 → Apps → Pangenome → Open at MICB**. To replay a guide link locally, replace only `https://epigenomegateway.wustl.edu` with `http://127.0.0.1:8000` before opening it. Keep the entire fragment beginning with `#pangenome=`. Press Ctrl+C in the terminal to stop the server.

The [original release comparison](data/inputs.json) records [EG3 commit 370baf58c](https://github.com/twlab/eg3/tree/370baf58c441ed673e2f6c8b70b0eca41bc29854). The [video notes](videos/README.md#recording-notes) identify the recording build. Those historical revisions preserve the origins of the data and videos. The [v64.12.0 release](https://github.com/twlab/eg3/releases/tag/v64.12.0) supports both exercises.

From the tutorial root, run [`python3 data/check_examples.py`](data/check_examples.py) to check the figure guide and lesson links offline. It verifies the graph release, coordinates, row order, signal layers and pins encoded in each link. Opening the views still requires access to their data sources.

## Use a hosted pair

The release 2 preset uses the graph and path index links in [inputs.json](data/inputs.json) under `hosted`. The graph is about 10.05 GB and the index about 1.92 GB. Copy the addresses to the browser fields if working manually. Opening the addresses in new tabs can download the entire files.

1. In hg38 enter `chr6:31502001-31505200`. In **Apps → Pangenome**, choose **Open URL**.
2. Copy `hosted.graph.url` into **Public graph URL** and `hosted.pathIndex.url` into **Path index URL**. Click **Connect**.
3. Choose **GRCh38#0 → Link to hg38**, then **HG00438#1** and **HG00438#2**. Compare the labels with [intervals.tsv](data/intervals.tsv).

Use direct HTTPS addresses on hosts that support uncompressed byte ranges, HTTP 206, cross-origin GET and an exposed `Content-Range` header. The index host must expose a strong `ETag`. The pinned graph host must accept `If-Match`. If either file changes, verify the pairing before reuse. The browser checks the blocks it reads. For the full protocol and provider checks see the [EG3 version guide](https://github.com/twlab/eg3/blob/370baf58c441ed673e2f6c8b70b0eca41bc29854/docs/phase-19d.md).

## Rebuild the small example

The [example directory](example/) includes both files needed for step 6. This optional exercise shows how to prepare an index with the standalone [gbz-pathindex](https://github.com/twlab/gbz-pathindex) tool. Use Node.js 22.16+, a C++17 compiler and SQLite 3.37+ development files on little-endian Linux or macOS. Start in a new directory.

```sh
git clone https://github.com/twlab/gbz-pathindex.git
cd gbz-pathindex
node gbz-pathindex.mjs build examples/micb-kir3dl1.gbz.db examples/micb-kir3dl1.pathindex.db
node gbz-pathindex.mjs check examples/micb-kir3dl1.pathindex.db examples/micb-kir3dl1.gbz.db
```

Expect 1,376 sampled positions over 307,248 visits on 169 paths in format 2. The check verifies the original graph size and SHA-256 against the index metadata. Select both files from the tool's `examples/` directory in one dialog and repeat step 6. A different SQLite build can affect file bytes. Check the graph identity, the reported index format and the displayed intervals.

The bundled release 1 **MICB** shortcut uses the same small graph and computes temporary positions in the browser. The two-file example opens a precomputed index for that graph. A format 2 index can describe either release, but each index belongs to a specific graph file.

## Verify the selected base

[inputs.json](data/inputs.json) records the graph and index versions, checksums and assembly. The [projection test](https://github.com/twlab/eg3/blob/370baf58c441ed673e2f6c8b70b0eca41bc29854/scripts/benchmarks/hprc-projection.mjs) walks the selected subgraph to read the base at each projected contig coordinate. This check requires **local copies of the two large files** and is optional. Run it from a source checkout of EG3 commit `370baf58c` with the paths set to your copies.

```sh
node scripts/benchmarks/hprc-projection.mjs "$GRAPH" "$INDEX"
```

| Path | Contig | Position, one-based | Base in reference orientation |
| --- | --- | ---: | :---: |
| GRCh38#0 | chr6 | 31,502,371 | G |
| HG00438#1 | CM089172.1 | 31,454,265 | A |
| HG00438#2 | CM089191.1 | 31,430,910 | G |

For release 1, the [worked graph traversal](https://github.com/twlab/eg3/blob/370baf58c441ed673e2f6c8b70b0eca41bc29854/docs/phase-19b-graph-reads.md#project-the-result-onto-the-ruler) explains how the forward-strand T on the first donor contig becomes A in reference orientation.

## Read the tables

Both tables describe the complete visible window in this example. [intervals.tsv](data/intervals.tsv) gives the row labels, orientation, inclusive endpoints, lengths and counts. [changes.tsv](data/changes.tsv) lists the plotted events in order on hg38 chr6. An insertion labeled `after 31504248` falls between bases 31,504,248 and 31,504,249. A dash in the allele columns denotes an empty sequence.

The tables were checked against the rendered row labels and SVG event titles in Chrome. The small precomputed pair also reproduced the rows and events for the bundled example. Run `python3 data/check.py` in this repository to verify the two local checksums, counts and length calculations without a network connection. This arithmetic check cannot validate mappings at other loci.

## Check the donor sequences against NCBI

Run this optional test from the repository root with Python 3 and curl. It downloads five short FASTA intervals from NCBI, writes them to `data/` and regenerates [verification.tsv](data/verification.tsv). To repeat the test offline, omit `--fetch` after the first run.

```sh
python3 data/verify_micb.py --fetch
```

The [script](data/verify_micb.py) applies each plotted edit to the 3,200-base GRCh38 interval. It compares the reconstructed sequence with the donor accession after reverse-complementing the two release 1 intervals. All four sequences matched over 12,801 bases in total. This checks one locus against deposited sequences. The same sample appears in both releases.

HG00438#2 has three displayed changes in release 1 and two in release 2. The reconstructed 3,202 bases are identical. For HG00438#1 the two assembled sequences differ by one T in a run of 32 versus 31 Ts. The edit count alone cannot tell you whether the sequences differ.

## Scored insertion exercise

The offline [MICB lesson](micb.html) uses one-based donor coordinates on HG00438 haplotype 1, assembly GCA_018472595.2, contig CM089172.1. It combines the existing [sequence-only membership example](data/micb-boundaries.tsv) with the [17 percentages from Table 11](https://github.com/twlab/eg-pangenome-analysis/blob/87a38f569cb56c595a0f4f8a55f8c86483bc0f52/tables/table-11/input/cpg.tsv), originally measured with Oxford Nanopore and distributed through [UCSC GenArk](https://hgdownload.soe.ucsc.edu/hubs/GCA/018/472/595/GCA_018472595.2/contrib/hprc2annot/). The embedded TSV has SHA-256 `f233bcae8b8185b6b4707a70871faa7b7e4175e57c51b9b0fd7b09047d806b0d` including its final newline.

Each slider step tests whether both C and G fall within the selected 178 bases. The mean weights each included cytosine equally and retains measured zeros. The [checker](boundaries.md#check-the-export-offline) reconstructs membership and verifies both unrounded means. With `--lesson`, it also checks the embedded input digest and each measurement. The lesson downloads use the [EG3 boundary export format](https://github.com/twlab/eg3/tree/48157de0fb082c424ac5072df1a84a0a91e732b7). All 18 downloaded files matched the corresponding archived browser exports byte for byte. The example starts from recorded placements and scores. Repeating this calculation does not reprocess reads or establish sequence equivalence elsewhere.

Run `python3 data/test_boundaries.py` to check both examples and several error cases, including a score swap that preserves both means.

## Data and software credits

We thank the Human Pangenome Reference Consortium (BioProject PRJNA730823) and the National Human Genome Research Institute for supporting this resource. See [HPRC data-use guidance](https://humanpangenome.org/data-use/) for attribution and responsible use.

- The Human Pangenome Reference Consortium provides the [release 2 Minigraph-Cactus v2.1 GRCh38 graph](https://s3-us-west-2.amazonaws.com/human-pangenomics/index.html?prefix=pangenomes/freeze/release2/minigraph-cactus/v2.1/hprc-v2.1-mc-grch38/). WashU provides the [separate compact path index](https://github.com/twlab/eg3/blob/370baf58c441ed673e2f6c8b70b0eca41bc29854/docs/phase-19f.md).
- The small example uses the HPRC release 1 subset distributed with [GBZ-base](https://github.com/jltsiren/gbz-base/tree/2b230632b370ec3fb4a789059abd26960f44cd88/test-data) by Jouni Sirén and contributors. The [database packaged with EG3](https://github.com/twlab/eg3/tree/370baf58c441ed673e2f6c8b70b0eca41bc29854/eg-browser/src/components/pangenome/example) and the [upstream license](example/LICENSE.txt) are included here. We generated the separate local index with gbz-pathindex.
- Screenshots show the [WashU Epigenome Browser](https://github.com/twlab/eg3). The [browser terms](https://github.com/twlab/eg3/blob/370baf58c441ed673e2f6c8b70b0eca41bc29854/LICENSE.txt) and upstream data terms apply to their respective resources.

[micb]: https://epigenomegateway.wustl.edu/browser/?genome=hg38&position=chr6%3A31502001-31505200#pangenome=1.eyJncmFwaCI6ImhwcmMtMi4xIiwiYXNzZW1ibHkiOiJoZzM4IiwicG9zaXRpb24iOiJjaHI2OjMxNTAyMDAxLTMxNTA1MjAwIiwibGFuZXMiOlsiSEcwMDQzOCMxIiwiSEcwMDQzOCMyIl0sIm1vZGUiOiJsaW5lYXIiLCJsYXllcnMiOltdLCJ0cmFja3MiOltdfQ

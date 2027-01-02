---
title: "mash-dist(1)"
name: "mash-dist"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mash-dist/"
description: "mash-dist – estimate the distance of query sequences to references"
---

<p>mash-dist – estimate the distance of query sequences to references</p> <h2>SYNOPSIS</h2>
<pre><code>mash dist [options] &lt;reference&gt; &lt;query&gt; [&lt;query&gt;] ...</code></pre><h2>DESCRIPTION</h2>
<p>Estimate the distance of each query sequence to the reference. Both the reference and queries can be fasta or fastq, gzipped or not, or Mash sketch files (.msh) with matching k-mer sizes. Query files can also be files of file names (see <b>-l</b>). Whole files are compared by default (see <b>-i</b>). The output fields are [reference-ID, query-ID, distance, p-value, shared-hashes].</p> <h2>OPTIONS</h2>
<p><b>-h</b></p>
<p>Help</p>
<p><b>-p</b> &lt;int&gt;</p>
<p>Parallelism. This many threads will be spawned for processing. [1]</p> <h3>Input</h3>
<p><b>-l</b></p>
<p>List input. Each query file contains a list of sequence files, one per line. The reference file is not affected.</p> <h3>Output</h3>
<p><b>-t</b></p>
<p>Table output (will not report p-values, but fields will be blank if they do not meet the p-value threshold).</p>
<p><b>-v</b> &lt;num&gt;</p>
<p>Maximum p-value to report. (0-1) [1.0]</p>
<p><b>-d</b> &lt;num&gt;</p>
<p>Maximum distance to report. (0-1) [1.0]</p> <h3>Sketching</h3>
<p><b>-k</b> &lt;int&gt;</p>
<p>K-mer size. Hashes will be based on strings of this many nucleotides. Canonical nucleotides are used by default (see Alphabet options below). (1-32) [21]</p>
<p><b>-s</b> &lt;int&gt;</p>
<p>Sketch size. Each sketch will have at most this many non-redundant min-hashes. [1000]</p>
<p><b>-i</b></p>
<p>Sketch individual sequences, rather than whole files.</p>
<p><b>-w</b> &lt;num&gt;</p>
<p>Probability threshold for warning about low k-mer size. (0-1) [0.01]</p>
<p><b>-r</b></p>
<p>Input is a read set. See Reads options below. Incompatible with <b>-i</b>.</p> <h3>Sketching (reads)</h3>
<p><b>-b</b> &lt;size&gt;</p>
<p>Use a Bloom filter of this size (raw bytes or with K/M/G/T) to filter out unique k-mers. This is useful if exact filtering with <b>-m</b> uses too much memory. However, some unique k-mers may pass erroneously, and copies cannot be counted beyond 2. Implies <b>-r</b>.</p>
<p><b>-m</b> &lt;int&gt;</p>
<p>Minimum copies of each k-mer required to pass noise filter for reads. Implies <b>-r</b>. [1]</p>
<p><b>-c</b> &lt;num&gt;</p>
<p>Target coverage. Sketching will conclude if this coverage is reached before the end of the input file (estimated by average k-mer multiplicity). Implies <b>-r</b>.</p>
<p><b>-g</b> &lt;size&gt;</p>
<p>Genome size. If specified, will be used for p-value calculation instead of an estimated size from k-mer content. Implies <b>-r</b>.</p> <h3>Sketching (alphabet)</h3>
<p><b>-n</b></p>
<p>Preserve strand (by default, strand is ignored by using canonical DNA k-mers, which are alphabetical minima of forward-reverse pairs). Implied if an alphabet is specified with <b>-a</b> or <b>-z</b>.</p>
<p><b>-a</b></p>
<p>Use amino acid alphabet (A-Z, except BJOUXZ). Implies <b>-n</b>, <b>-k</b> 9.</p>
<p><b>-z</b> &lt;text&gt;</p>
<p>Alphabet to base hashes on (case ignored by default; see <b>-Z</b>). K-mers with other characters will be ignored. Implies <b>-n</b>.</p>
<p><b>-Z</b></p>
<p>Preserve case in k-mers and alphabet (case is ignored by default). Sequence letters whose case is not in the current alphabet will be skipped when sketching.</p> <h2>SEE ALSO</h2>
<p>mash(1)</p>

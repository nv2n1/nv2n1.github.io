---
title: "mash-triangle(1)"
name: "mash-triangle"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mash-triangle/"
description: "mash-triangle – estimate a lower-triangular distance matrix"
---

<p>mash-triangle – estimate a lower-triangular distance matrix</p> <h2>SYNOPSIS</h2>
<pre><code>mash triangle [options] &lt;seq1&gt; [&lt;seq2&gt;] ...</code></pre><h2>DESCRIPTION</h2>
<p>Estimate the distance of each input sequence to every other input sequence. Outputs a lower-triangular distance matrix in relaxed Phylip format. The input sequences can be fasta or fastq, gzipped or not, or Mash sketch files (.msh) with matching k-mer sizes. Input files can also be files of file names (see -l). If more than one input file is provided, whole files are compared by default (see -i).</p> <h2>OPTIONS</h2>
<p><b>-h</b></p>
<p>Help</p>
<p><b>-p</b> &lt;int&gt;</p>
<p>Parallelism. This many threads will be spawned for processing. [1]</p> <h3>Input</h3>
<p><b>-l</b></p>
<p>List input. Each query file contains a list of sequence files, one per line. The reference file is not affected.</p> <h3>Output</h3>
<p><b>-C</b></p>
<p>Use comment fields for sequence names instead of IDs.</p>
<p><b>-E</b></p>
<p>Output edge list instead of Phylip matrix, with fields [seq1, seq2, dist, p-val, shared-hashes].</p>
<p><b>-v</b> &lt;num&gt;</p>
<p>Maximum p-value to report in edge list. Implies -E. (0-1) [1.0]</p>
<p><b>-d</b> &lt;num&gt;</p>
<p>Maximum distance to report in edge list. Implies -E. (0-1) [1.0]</p> <h3>Sketching</h3>
<p><b>-k</b> &lt;int&gt;</p>
<p>K-mer size. Hashes will be based on strings of this many nucleotides. Canonical nucleotides are used by default (see Alphabet options below). (1-32) [21]</p>
<p><b>-s</b> &lt;int&gt;</p>
<p>Sketch size. Each sketch will have at most this many non-redundant min-hashes. [1000]</p>
<p><b>-i</b></p>
<p>Sketch individual sequences, rather than whole files, e.g. for multi-fastas of single-chromosome genomes or pair-wise gene comparisons.</p>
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

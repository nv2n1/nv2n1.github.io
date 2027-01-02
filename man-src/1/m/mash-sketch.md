---
title: "mash-sketch(1)"
name: "mash-sketch"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mash-sketch/"
description: "mash-sketch – create sketches (reduced representations for fast operations)"
---

<p>mash-sketch – create sketches (reduced representations for fast operations)</p> <h2>SYNOPSIS</h2>
<pre><code>mash sketch [options] fast(a|q)[.gz] ...</code></pre><h2>DESCRIPTION</h2>
<p>Create a sketch file, which is a reduced representation of a sequence or set of sequences (based on min-hashes) that can be used for fast distance estimations. Input can be fasta or fastq files (gzipped or not), and &quot;-&quot; can be given to read from standard input. Input files can also be files of file names (see <b>-l</b>). For output, one sketch file will be generated, but it can have multiple sketches within it, divided by sequences or files (see <b>-i</b>). By default, the output file name will be the first input file with a '.msh' extension, or 'stdin.msh' if standard input is used (see <b>-o</b>).</p> <h2>OPTIONS</h2>
<p><b>-h</b></p>
<p>Help</p>
<p><b>-p</b> &lt;int&gt;</p>
<p>Parallelism. This many threads will be spawned for processing. [1]</p> <h3>Input</h3>
<p><b>-l</b></p>
<p>List input. Each file contains a list of sequence files, one per line.</p> <h3>Output</h3>
<p><b>-o</b> &lt;path&gt;</p>
<p>Output prefix (first input file used if unspecified). The suffix '.msh' will be appended.</p> <h3>Sketching</h3>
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

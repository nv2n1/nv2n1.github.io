---
title: "gt-seqmutate(1)"
name: "gt-seqmutate"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gt-seqmutate/"
description: "gt-seqmutate – Mutate the sequences of the given sequence file(s)."
---

<p>gt-seqmutate – Mutate the sequences of the given sequence file(s).</p> <h2>SYNOPSIS</h2>
<pre><code>gt seqmutate [option ...] [sequence_file ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>-rate</b> [<i>value</i>]</p>
<p>set the mutation rate (default: 1)</p>
<p><b>-width</b> [<i>value</i>]</p>
<p>set output width for FASTA sequence printing (0 disables formatting) (default: 0)</p>
<p><b>-o</b> [<i>filename</i>]</p>
<p>redirect output to specified file (default: undefined)</p>
<p><b>-gzip</b> [<i>yes|no</i>]</p>
<p>write gzip compressed output file (default: no)</p>
<p><b>-bzip2</b> [<i>yes|no</i>]</p>
<p>write bzip2 compressed output file (default: no)</p>
<p><b>-force</b> [<i>yes|no</i>]</p>
<p>force writing to output file (default: no)</p>
<p><b>-help</b></p>
<p>display help and exit</p>
<p><b>-version</b></p>
<p>display version information and exit</p>
<p>For each position in the given sequences it is randomly determined with probability (mutation rate / 100) if the given position is mutated. If so, in 80% of the cases a substitution is performed, in 10% an insertion, and in 10% a deletion, respectively. For substitution and insertion events, the nucleotide is generated randomly without regard to the original nucleotide. That is, resubstitutions are possible. This procedure equals the one described on page 1867 of the following paper:</p>
<p><i>T.D. Wu and C.K. Watanabe. GMAP: a genomic mapping and alignment program for mRNA and EST sequences. Bioinformatics, 21(9):1859-1875, 2005.</i></p> <h2>REPORTING BUGS</h2>
<p>Report bugs to https://github.com/genometools/genometools/issues.</p>

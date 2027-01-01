---
title: "gt-seqtransform(1)"
name: "gt-seqtransform"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gt-seqtransform/"
description: "gt-seqtransform – Perform simple transformations on the given sequence file(s)."
---

<p>gt-seqtransform – Perform simple transformations on the given sequence file(s).</p> <h2>SYNOPSIS</h2>
<pre><code>gt seqtransform [option ...] [sequence_file ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>-addstopaminos</b> [<i>yes|no</i>]</p>
<p>append stop amino acids (<i>*</i>) to given protein sequences, if not already present (default: no)</p>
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
<p>display version information and exit</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to https://github.com/genometools/genometools/issues.</p>

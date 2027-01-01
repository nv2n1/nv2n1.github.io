---
title: "gt-seqtranslate(1)"
name: "gt-seqtranslate"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gt-seqtranslate/"
description: "gt-seqtranslate – Translates a nucleotide sequence into a protein sequence."
---

<p>gt-seqtranslate – Translates a nucleotide sequence into a protein sequence.</p> <h2>SYNOPSIS</h2>
<pre><code>gt seqtranslate [option ...] [files]</code></pre><h2>DESCRIPTION</h2>
<p><b>-reverse</b> [<i>yes|no</i>]</p>
<p>also translate reverse complements (default: yes)</p>
<p><b>-fastawidth</b> [<i>value</i>]</p>
<p>width of the FASTA output, 0 for unlimited (default: 60)</p>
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

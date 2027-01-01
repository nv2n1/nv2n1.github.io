---
title: "gt-convertseq(1)"
name: "gt-convertseq"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gt-convertseq/"
description: "gt-convertseq – Parse and convert sequence file formats (FASTA/FASTQ, GenBank, EMBL)."
---

<p>gt-convertseq – Parse and convert sequence file formats (FASTA/FASTQ, GenBank, EMBL).</p> <h2>SYNOPSIS</h2>
<pre><code>gt convertseq [options] file [...]</code></pre><h2>DESCRIPTION</h2>
<p><b>-v</b> [<i>yes|no</i>]</p>
<p>be verbose (default: no)</p>
<p><b>-r</b> [<i>yes|no</i>]</p>
<p>reverse complement sequences (default: no)</p>
<p><b>-showfilelengthvalues</b> [<i>yes|no</i>]</p>
<p>show filelengths (default: no)</p>
<p><b>-noseq</b> [<i>yes|no</i>]</p>
<p>do not show sequences (default: no)</p>
<p><b>-fastawidth</b> [<i>value</i>]</p>
<p>FASTA output line width, 0 for unlimited (default: 60)</p>
<p><b>-contractdnawc</b> [<i>yes|no</i>]</p>
<p>replace stretches of DNA wildcards with a single <i>N</i> (default: no)</p>
<p><b>-contractproteinwc</b> [<i>yes|no</i>]</p>
<p>replace stretches of protein wildcards with a single <i>X</i> (default: no)</p>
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

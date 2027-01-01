---
title: "gt-encseq-info(1)"
name: "gt-encseq-info"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gt-encseq-info/"
description: "gt-encseq-info – Display meta-information about an encoded sequence."
---

<p>gt-encseq-info – Display meta-information about an encoded sequence.</p> <h2>SYNOPSIS</h2>
<pre><code>gt encseq info [option ...] indexname</code></pre><h2>DESCRIPTION</h2>
<p><b>-nomap</b> [<i>yes|no</i>]</p>
<p>do not map encoded sequence (gives less information) (default: no)</p>
<p><b>-mirrored</b> [<i>yes|no</i>]</p>
<p>use mirrored encoded sequence (DNA only) (default: no)</p>
<p><b>-noindexname</b> [<i>yes|no</i>]</p>
<p>do not output index name (default: no)</p>
<p><b>-show_alphabet</b> [<i>yes|no</i>]</p>
<p>output alphabet definition (default: no)</p>
<p><b>-n50</b> [<i>yes|no</i>]</p>
<p>show N50 values (minimum length of largest sequences for covering at least 50% of total sequence length) (default: no)</p>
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

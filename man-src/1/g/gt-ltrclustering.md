---
title: "gt-ltrclustering(1)"
name: "gt-ltrclustering"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gt-ltrclustering/"
description: "gt-ltrclustering – Cluster features of LTRs."
---

<p>gt-ltrclustering – Cluster features of LTRs.</p> <h2>SYNOPSIS</h2>
<pre><code>gt ltrclustering [option ...] indexname [GFF3_file ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>-psmall</b> [<i>value</i>]</p>
<p>specify how many percent of the smaller sequence a match needs to cover in order to cluster the two sequences of the match. (default: 0)</p>
<p><b>-plarge</b> [<i>value</i>]</p>
<p>specify how many percent of the larger sequence a match needs to cover in order to cluster the two sequences of the match. (default: 0)</p>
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

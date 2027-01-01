---
title: "gt-interfeat(1)"
name: "gt-interfeat"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gt-interfeat/"
description: "gt-interfeat – Add intermediary features between outside features in given GFF3 file(s)."
---

<p>gt-interfeat – Add intermediary features between outside features in given GFF3 file(s).</p> <h2>SYNOPSIS</h2>
<pre><code>gt interfeat [option ...] [GFF3_file ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>-outside</b> [<i>string</i>]</p>
<p>set outside type (default: exon)</p>
<p><b>-inter</b> [<i>string</i>]</p>
<p>set intermediary type (default: intron)</p>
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

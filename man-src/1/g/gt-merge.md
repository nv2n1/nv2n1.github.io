---
title: "gt-merge(1)"
name: "gt-merge"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gt-merge/"
description: "gt-merge – Merge sorted GFF3 files in sorted fashion."
---

<p>gt-merge – Merge sorted GFF3 files in sorted fashion.</p> <h2>SYNOPSIS</h2>
<pre><code>gt merge [option ...] [GFF3_file ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>-retainids</b> [<i>yes|no</i>]</p>
<p>when available, use the original IDs provided in the source file (memory consumption is proportional to the input file size(s)) (default: no)</p>
<p><b>-tidy</b> [<i>yes|no</i>]</p>
<p>try to tidy the GFF3 files up during parsing (default: no)</p>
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

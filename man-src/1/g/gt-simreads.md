---
title: "gt-simreads(1)"
name: "gt-simreads"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gt-simreads/"
description: "gt-simreads – Simulate sequencing reads from random positions in the input sequence(s)."
---

<p>gt-simreads – Simulate sequencing reads from random positions in the input sequence(s).</p> <h2>SYNOPSIS</h2>
<pre><code>gt simreads [option ...] &lt;encseq&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>-num</b> [<i>value</i>]</p>
<p>desired number of reads (default: undefined)</p>
<p><b>-coverage</b> [<i>value</i>]</p>
<p>desired coverage of the reads (default: undefined)</p>
<p><b>-len</b> [<i>value</i>]</p>
<p>fixed read length (default: undefined)</p>
<p><b>-minlen</b> [<i>value</i>]</p>
<p>minimal read length (default: undefined)</p>
<p><b>-maxlen</b> [<i>value</i>]</p>
<p>maximal read length (default: undefined)</p>
<p><b>-distlen</b> [<i>string</i>]</p>
<p>use read length distribution file (in the output format of the seqstat tool) (default: undefined)</p>
<p><b>-o</b> [<i>filename</i>]</p>
<p>redirect output to specified file (default: undefined)</p>
<p><b>-gzip</b> [<i>yes|no</i>]</p>
<p>write gzip compressed output file (default: no)</p>
<p><b>-bzip2</b> [<i>yes|no</i>]</p>
<p>write bzip2 compressed output file (default: no)</p>
<p><b>-force</b> [<i>yes|no</i>]</p>
<p>force writing to output file (default: no)</p>
<p><b>-p</b> [<i>yes|no</i>]</p>
<p>show a progress bar (default: no)</p>
<p><b>-v</b> [<i>yes|no</i>]</p>
<p>be verbose (default: no)</p>
<p><b>-ds</b> [<i>string</i>]</p>
<p>output distribution of starting positions to specified file (default: undefined)</p>
<p><b>-dl</b> [<i>string</i>]</p>
<p>output distribution of read lengths to specified file (default: undefined)</p>
<p><b>-ss</b> [<i>yes|no</i>]</p>
<p>simulate reads in forward direction only (default: no)</p>
<p><b>-help</b></p>
<p>display help for basic options and exit</p>
<p><b>-help+</b></p>
<p>display help for all options and exit</p>
<p><b>-version</b></p>
<p>display version information and exit</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;gonnella@zbh.uni-hamburg.de&gt;.</p>

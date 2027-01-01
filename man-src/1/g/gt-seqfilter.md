---
title: "gt-seqfilter(1)"
name: "gt-seqfilter"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gt-seqfilter/"
description: "gt-seqfilter – Filter the given sequence file(s) and show the results on stdout."
---

<p>gt-seqfilter – Filter the given sequence file(s) and show the results on stdout.</p> <h2>SYNOPSIS</h2>
<pre><code>gt seqfilter [option ...] [sequence_file ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>-minlength</b> [<i>value</i>]</p>
<p>set minimum length a sequence must have to pass the filter (default: undefined)</p>
<p><b>-maxlength</b> [<i>value</i>]</p>
<p>set maximum length a sequence can have to pass the filter (default: undefined)</p>
<p><b>-maxseqnum</b> [<i>value</i>]</p>
<p>set the maximum number of sequences which can pass the filter (default: undefined)</p>
<p><b>-sample</b> [<i>value</i>]</p>
<p>set a probability for each sequence to pass the filter (default: 1.000000)</p>
<p><b>-step</b> [<i>value</i>]</p>
<p>only every <i>step</i>-th sequence passes the filter (default: 1)</p>
<p><b>-nowildcards</b> [<i>yes|no</i>]</p>
<p>filter out seqences containing wildcards (default: no)</p>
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

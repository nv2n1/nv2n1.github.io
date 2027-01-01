---
title: "gt-encseq2spm(1)"
name: "gt-encseq2spm"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gt-encseq2spm/"
description: "gt-encseq2spm – Compute suffix prefix matches from encoded sequence."
---

<p>gt-encseq2spm – Compute suffix prefix matches from encoded sequence.</p> <h2>SYNOPSIS</h2>
<pre><code>gt encseq2spm [option ...] [file]</code></pre><h2>DESCRIPTION</h2>
<p><b>-l</b> [<i>value</i>]</p>
<p>specify the minimum length (default: 0)</p>
<p><b>-parts</b> [<i>value</i>]</p>
<p>specify the number of parts (default: 0)</p>
<p><b>-memlimit</b> [<i>string</i>]</p>
<p>specify maximal amount of memory to be used during index construction (in bytes, the keywords <i>MB</i> and <i>GB</i> are allowed) (default: undefined)</p>
<p><b>-singlestrand</b> [<i>yes|no</i>]</p>
<p>use only the forward strand of the sequence (default: no)</p>
<p><b>-spm</b> [<i>string</i>]</p>
<p>specify output for spms (default: undefined)</p>
<p><b>-ii</b> [<i>string</i>]</p>
<p>specify the input sequence (default: undefined)</p>
<p><b>-v</b> [<i>yes|no</i>]</p>
<p>be verbose (default: no)</p>
<p><b>-help</b></p>
<p>display help and exit</p>
<p><b>-version</b></p>
<p>display version information and exit</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to https://github.com/genometools/genometools/issues.</p>

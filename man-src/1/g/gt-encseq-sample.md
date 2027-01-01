---
title: "gt-encseq-sample(1)"
name: "gt-encseq-sample"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gt-encseq-sample/"
description: "gt-encseq-sample – Decode/extract encoded sequences by random choice."
---

<p>gt-encseq-sample – Decode/extract encoded sequences by random choice.</p> <h2>SYNOPSIS</h2>
<pre><code>gt encseq sample (sequence_file|indexname)</code></pre><h2>DESCRIPTION</h2>
<p><b>-mirrored</b> [<i>yes|no</i>]</p>
<p>virtually append the reverse complement of each sequence (default: no)</p>
<p><b>-lossless</b> [<i>yes|no</i>]</p>
<p>allow lossless original sequence retrieval (default: no)</p>
<p><b>-dir</b> [<i>string</i>]</p>
<p>specify reading direction (fwd, cpl, rev, rcl) (default: fwd)</p>
<p><b>-singlechars</b> [<i>yes|no</i>]</p>
<p>do not use a GtEncseqReader but access each sequence character separately (default: no)</p>
<p><b>-length</b> [<i>value</i>]</p>
<p>minimum length to be extracted (default: undefined)</p>
<p><b>-seqrange</b> [<i>start</i> <i>end</i>]</p>
<p>extract multiple consecutive sequences (default: undefined)</p>
<p><b>-output</b> [<i>...</i>]</p>
<p>specify output format (choose from fasta|concat) (default: fasta)</p>
<p><b>-sepchar</b> [<i>string</i>]</p>
<p>specify character to print as GT_SEPARATOR (default: |)</p>
<p><b>-help</b></p>
<p>display help for basic options and exit</p>
<p><b>-help+</b></p>
<p>display help for all options and exit</p>
<p><b>-version</b></p>
<p>display version information and exit</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to https://github.com/genometools/genometools/issues.</p>

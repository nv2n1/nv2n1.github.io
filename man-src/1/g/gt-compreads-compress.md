---
title: "gt-compreads-compress(1)"
name: "gt-compreads-compress"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gt-compreads-compress/"
description: "gt-compreads-compress – Generates compact encoding for fastq data."
---

<p>gt-compreads-compress – Generates compact encoding for fastq data.</p> <h2>SYNOPSIS</h2>
<pre><code>gt compreads compress [option ...] (-files file [...])</code></pre><h2>DESCRIPTION</h2>
<p><b>-descs</b> [<i>yes|no</i>]</p>
<p>encode descriptions (default: no)</p>
<p><b>-files</b></p>
<p>File(s) containing reads.</p>
<p><b>-name</b> [<i>string</i>]</p>
<p>specify base name for HCR to be generated. Only mandatory, if more than one file was given. (default: undefined)</p>
<p><b>-smap</b> [<i>string</i>]</p>
<p>file containing alphabet description. If &quot;-smap&quot; is not set, dna alphabet is used. (default: undefined)</p>
<p><b>-qrange</b> [<i>start</i> <i>end</i>]</p>
<p>specify range of quality values. All values smaller or equal to the lower bound will be converted to the lower bound. All values equal or larger than the upper bound will be converted to the upper bound. (default: undefined)</p>
<p><b>-srate</b> [<i>value</i>]</p>
<p>sampling rate, set to sensible default depending on sampling method (default: undefined)</p>
<p><b>-stype</b> [<i>...</i>]</p>
<p>type of sampling one of regular - page - none (default: page)</p>
<p><b>-help</b></p>
<p>display help and exit</p>
<p><b>-version</b></p>
<p>display version information and exit</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to https://github.com/genometools/genometools/issues.</p>

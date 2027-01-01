---
title: "gt-eval(1)"
name: "gt-eval"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gt-eval/"
description: "gt-eval – Compare annotation files and show accuracy measures (prediction vs. reference)."
---

<p>gt-eval – Compare annotation files and show accuracy measures (prediction vs. reference).</p> <h2>SYNOPSIS</h2>
<pre><code>gt eval reference_file prediction_file</code></pre><h2>DESCRIPTION</h2>
<p><b>-nuc</b> [<i>yes|no</i>]</p>
<p>evaluate nucleotide level (memory consumption is proportional to the input file sizes) (default: yes)</p>
<p><b>-ltr</b> [<i>yes|no</i>]</p>
<p>evaluate a LTR retrotransposon prediction instead of a gene prediction (all LTR_retrotransposon elements are considered to have an undetermined strand) (default: no)</p>
<p><b>-ltrdelta</b> [<i>value</i>]</p>
<p>set allowed delta for LTR borders to be considered equal (default: 20)</p>
<p><b>-v</b> [<i>yes|no</i>]</p>
<p>be verbose (default: no)</p>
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
<p>display version information and exit</p>
<p>The program shows sensitivity and specificity values for certain feature types (e.g., gene, mRNA, and exon). For some feature types the number of missing and wrong features of that type is also shown. Thereby, “missing” means the number of features of that type from the “reference” without overlap to a feature of that type from the “prediction”. Vice versa, “wrong” denotes the number of features of that type from the “prediction” without overlap to a feature of that type from the “reference”.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to https://github.com/genometools/genometools/issues.</p>

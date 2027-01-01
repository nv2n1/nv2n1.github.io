---
title: "gdal-dataset-check(1)"
name: "gdal-dataset-check"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-dataset-check/"
description: "gdal-dataset-check – Check whether there are errors when reading the content of a dataset"
---

<p>gdal-dataset-check – Check whether there are errors when reading the content of a dataset</p>
<p>Added in version 3.13.</p>

<p><b>gdal dataset check</b> check whether there are errors when reading the content of a dataset and return 1 as the program exit code (or in the <b>return-code</b> output parameter of the algorithm) if that happens, or 0 when no errors are detected.</p>
<p><b>WARNING:</b></p> <p>Most drivers or data formats do not have a built-in integrity mechanism. Thus a successful run of that program does not necessarily mean that the dataset is identical to the state it had just after being generated. The checks performed are generally sufficient to detect whether the dataset is truncated compared to its expected size, but this is not even necessarily guaranteed for some formats (for example the CSV driver may not be able to detect truncation).</p><h2>SYNOPSIS</h2>
<pre><code>Usage: gdal dataset check [OPTIONS] &lt;INPUT&gt;
Check whether there are errors when reading the content of a dataset.
Positional arguments:
  -i, --input &lt;INPUT&gt;                  Input raster, vector or multidimensional raster dataset [required]
Common Options:
  -h, --help                           Display help message and exit
  --json-usage                         Display usage as JSON document and exit
  --config &lt;KEY&gt;=&lt;VALUE&gt;               Configuration option [may be repeated]
  -q, --quiet                          Quiet mode (no progress bar or warning message) [not available in pipelines]
Advanced Options:
  --oo, --open-option &lt;KEY&gt;=&lt;VALUE&gt;    Open options [may be repeated]
  --if, --input-format &lt;INPUT-FORMAT&gt;  Input formats [may be repeated]</code></pre><h2>OPTIONS</h2> <dl> 
<dt><b>--input &lt;FILENAME&gt;</b></dt> 
<dd>Input vector, raster or multidimensional dataset. Required.</dd>
</dl><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1: Check whether there are errors when reading a dataset</h3> 
<pre>$ gdal dataset check NE1_50M_SR_W.tif
</pre>
<h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>

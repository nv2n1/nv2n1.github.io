---
title: "gdal-dataset-delete(1)"
name: "gdal-dataset-delete"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-dataset-delete/"
description: "gdal-dataset-delete – Delete dataset(s)"
---

<p>gdal-dataset-delete – Delete dataset(s)</p>
<p>Added in version 3.12.</p>

<p><b>gdal dataset delete</b> delete dataset(s), including potential side-car/associated files.</p> <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal dataset delete [OPTIONS] &lt;FILENAME&gt;
Delete dataset(s).
Positional arguments:
  --filename &lt;FILENAME&gt;   File or directory name [may be repeated] [required]
Common Options:
  -h, --help              Display help message and exit
  --json-usage            Display usage as JSON document and exit
  --config &lt;KEY&gt;=&lt;VALUE&gt;  Configuration option [may be repeated]
Advanced Options:
  -f, --format &lt;FORMAT&gt;   Dataset format</code></pre><h2>OPTIONS</h2> <dl> 
<dt><b>--filename &lt;FILENAME&gt;</b></dt> 
<dd>Any file name or directory name. Required. May be repeated</dd>
</dl><dl> 
<dt><b>-f, ---format &lt;FORMAT&gt;</b></dt> 
<dd>Dataset format. Helps if automatic detection does not work.</dd>
</dl><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1: Delete a dataset</h3> 
<pre>$ gdal dataset delete NE1_50M_SR_W.tif
</pre>
<h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>

---
title: "gdal-raster-overview-delete(1)"
name: "gdal-raster-overview-delete"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-raster-overview-delete/"
description: "gdal-raster-overview-delete – Delete overviews of a raster dataset"
---

<p>gdal-raster-overview-delete – Delete overviews of a raster dataset</p>
<p>Added in version 3.11.</p>
 <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal raster overview delete [OPTIONS] &lt;INPUT&gt;
Deleting overviews.
Positional arguments:
  -i, --dataset, --input &lt;INPUT&gt;     Dataset (to be updated in-place, unless --external) [required]
Common Options:
  -h, --help                         Display help message and exit
  --json-usage                       Display usage as JSON document and exit
  --config &lt;KEY&gt;=&lt;VALUE&gt;             Configuration option [may be repeated]
  -q, --quiet                        Quiet mode (no progress bar or warning message) [not available in pipelines]
Options:
  --external                         Delete external overviews
Advanced Options:
  --oo, --open-option &lt;KEY&gt;=&lt;VALUE&gt;  Open options [may be repeated]</code></pre><h2>DESCRIPTION</h2>
<p><b>gdal raster overview delete</b> can be used to delete all existing overviews of a dataset.</p>
<p><b>NOTE:</b></p> <p>For most file formats (including GeoTIFF or GeoPackage), the space previously occupied by the removed overviews may not be reclaimed. It might be needed for use <i>gdal raster convert</i> to create a new compact dataset.</p><h2>PROGRAM-SPECIFIC OPTIONS</h2> <dl> 
<dt><b>--dataset &lt;DATASET&gt;</b></dt> 
<dd>Dataset name, to be updated in-place by default (unless <i>--external</i> is specified). Required.</dd>
</dl><dl> 
<dt><b>--external</b></dt> 
<dd>Remove external <b>.ovr</b> overviews.</dd>
</dl><h2>STANDARD OPTIONS</h2> <dl> 
<dt><b>--oo, --open-option &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Dataset open option (format specific). <p>May be repeated.</p> </dd>
</dl><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1: Delete overviews of a GeoTIFF file.</h3> 
<pre>gdal raster overview delete my.tif
</pre>
<h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>

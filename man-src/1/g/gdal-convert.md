---
title: "gdal-convert(1)"
name: "gdal-convert"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-convert/"
description: "gdal-convert – Convert a dataset"
---

<p>gdal-convert – Convert a dataset</p>
<p>Added in version 3.11.</p>

<p>Acts as a shortcut for <i>gdal raster convert</i> or <i>gdal vector convert</i> depending on the nature of the specified dataset.</p> <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal convert [OPTIONS] &lt;INPUT&gt; &lt;OUTPUT&gt;
Convert a dataset (shortcut for 'gdal raster convert' or 'gdal vector convert').
Positional arguments:
  -i, --input &lt;INPUT&gt;                                  Input raster, vector or multidimensional raster dataset [required]
  -o, --output &lt;OUTPUT&gt;                                Output raster, vector or multidimensional raster dataset (created by algorithm) [required]
Common Options:
  -h, --help                                           Display help message and exit
  --json-usage                                         Display usage as JSON document and exit
  --config &lt;KEY&gt;=&lt;VALUE&gt;                               Configuration option [may be repeated]
  -q, --quiet                                          Quiet mode (no progress bar or warning message) [not available in pipelines]
Options:
  -f, --of, --format, --output-format &lt;OUTPUT-FORMAT&gt;  Output format
For all options, run 'gdal raster convert --help' or 'gdal vector convert --help'</code></pre><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1: Converting file utm.tif to GeoPackage raster</h3> 
<pre>$ gdal convert utm.tif utm.gpkg
</pre>
<h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>

---
title: "gdal-vector-read(1)"
name: "gdal-vector-read"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-vector-read/"
description: "gdal-vector-read – Read a vector dataset (pipeline only)"
---

<p>gdal-vector-read – Read a vector dataset (pipeline only)</p>
<p>Added in version 3.11.</p>
 <h2>DESCRIPTION</h2>
<p>The <b>read</b> operation is for use in a <i>gdal pipeline</i> only, and reads a single input vector dataset. This is the first step of a pipeline.</p> <h2>SYNOPSIS</h2>
<pre><code>* read [OPTIONS] &lt;INPUT&gt;
------------------------
Read a vector dataset.
Positional arguments:
  -i, --input &lt;INPUT&gt;                       Input vector datasets [required]
Options:
  -l, --layer, --input-layer &lt;INPUT-LAYER&gt;  Input layer name(s) [may be repeated]
Advanced Options:
  --if, --input-format &lt;INPUT-FORMAT&gt;       Input formats [may be repeated]
  --oo, --open-option &lt;KEY&gt;=&lt;VALUE&gt;         Open options [may be repeated]</code></pre><h2>STANDARD OPTIONS</h2> <dl> 
<dt><b>--if, --input-format &lt;format&gt;</b></dt> 
<dd>Format/driver name to be attempted to open the input file(s). It is generally not necessary to specify it, but it can be used to skip automatic driver detection, when it fails to select the appropriate driver. This option can be repeated several times to specify several candidate drivers. Note that it does not force those drivers to open the dataset. In particular, some drivers have requirements on file extensions. <p>May be repeated.</p> </dd>
</dl><dl> 
<dt><b>--oo, --open-option &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Dataset open option (format specific). <p>May be repeated.</p> </dd>
</dl><h2>EXAMPLES</h2> <h3>Example 1: Read a GeoPackage file</h3> 
<pre>$ gdal vector pipeline read input.gpkg ! ... [other commands here] ...
</pre>
<h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>

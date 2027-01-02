---
title: "hdfcomp(1)"
name: "hdfcomp"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hdfcomp/"
description: "hdfcomp – compress 8-bit raster images in an HDF file"
---

<p>hdfcomp – compress 8-bit raster images in an HDF file</p> <h2>SYNOPSIS</h2>
<pre><code>hdfcomp output-filename [-c|-r|-i] input-filename-1 [-c|-r|-i] input-filename-2...</code></pre><h2>DESCRIPTION</h2>
<p><b>hdfcomp</b> reads RIS8 images from a set of HDF files, compresses them and stores the compressed data in a second HDF file. If the output HDF file exists, the compressed images will be appended to it.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-r</b></dt> 
<dd>No Compression. Apply no compression to the output data. (the default).</dd> 
<dt><b>-c</b></dt> 
<dd>Run length coding. Compress the output data using run-length encoding.</dd> 
<dt><b>-i</b></dt> 
<dd>IMCOMP Compression. Compress the output data using the IMCOMP method.</dd>
</dl> <h2>EXAMPLES</h2>
<p>A directory contains twenty files named &quot;storm001&quot;, &quot;storm002&quot;, ... &quot;storm020&quot;. Each of these files contains a single RIS8 image. To compress these images using run-length encoding and store them in a file named &quot;altcomp.hdf&quot;, use the following hdfcomp command:</p>
<pre>        hdfcomp allcomp.hdf -c storm*.hdf
</pre> <h2>SEE ALSO</h2>
<p><b>hdfpack</b>(1), <b>hdf</b>(5)</p>

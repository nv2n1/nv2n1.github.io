---
title: "ristosds(1)"
name: "ristosds"
section: "1"
letter: "r"
url: "/docs/linux/man/1-ristosds/"
description: "ristosds – convert several RIS8 images to one 3D SDS"
---

<p>ristosds – convert several RIS8 images to one 3D SDS</p> <h2>SYNOPSIS</h2>
<pre><code>ristosds input-file-1, input-file-2... [-o output-file]</code></pre><h2>DESCRIPTION</h2>
<p><b>ristosds</b> creates a single HDF file consisting of a three-dimensional Scientific Data Set (SDS) from a set of HDF files containing one or more raster images. All images in the input HDF files must have the same dimensions. If a palette is to be included with the images, it should be in the first HDF input file. Only one palette can be associated with the images; any additional palette data encountered by the utility after the first palette has been processed will be ignored.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-o</b> <i>outfile</i></dt> 
<dd>Write the output to <i>outfile</i>.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The contents of a directory consists of 20 files named &quot;storm001.hdf&quot;, &quot;storm002.hdf&quot;. ... &quot;storm020.hdf&quot;. Each file contains a single RIS8 with a 100 x 200 raster image. A file that combines these 20 raster images into a 32-bit floating-point SDS with the dimensions 100 x 200 x 20 can be created with the following <b>ristosds</b> command:</p>
<pre>        ristosds storm*.hdf -o storm.hdf
</pre> <h2>SEE ALSO</h2>
<p><b>hdf</b>(5).</p>

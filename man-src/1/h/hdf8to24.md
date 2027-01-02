---
title: "hdf8to24(1)"
name: "hdf8to24"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hdf8to24/"
description: "hdf8to24 – convert an 8-bit image in an HDF file to a 24-bit image in another HDF file"
---

<p>hdf8to24 – convert an 8-bit image in an HDF file to a 24-bit image in another HDF file</p> <h2>SYNOPSIS</h2>
<pre><code>hdf8to24 [-sscale] [-jquality] input_hdf_file output_hdf_file</code></pre><h2>DESCRIPTION</h2>
<p><b>hdf8to24</b> converts an 8-bit image in an HDF file into a 24-bit image in an other HDF file.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-s</b><i>scale</i></dt> 
<dd>set scale for magnifying the 8-bit input file. scales between 0 and 1 shrink the image, scales greater than 1 expand the image. Defaults to 1</dd> 
<dt><b>-j</b><i>quality</i></dt> 
<dd>use JPEG compression to store the 24-bit image Defaults to no compression, or quality level 75, if no quality is specified.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>hdf</b>(5), <b>hdf24to8</b>(1)</p>

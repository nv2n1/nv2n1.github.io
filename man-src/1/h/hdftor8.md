---
title: "hdftor8(1)"
name: "hdftor8"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hdftor8/"
description: "hdftor8 – extract 8-Bit raster images and palettes from HDF file"
---

<p>hdftor8 – extract 8-Bit raster images and palettes from HDF file</p> <h2>SYNOPSIS</h2>
<pre><code>hdftor8 hdf-file [-i] [-v] [-r raster-image-file] [-p pallette-file]</code></pre><h2>DESCRIPTION</h2>
<p><b>hdftor8</b> extracts the raster images and/or palettes from an HDF file and stores them in one file that contains the raster image data and another that contains the palette data.</p>
<p>The names given for the raster image and palette files are interpreted by hdftor8 as follows: For each raster image file, the file name is given the extension &quot;.#.@.%&quot;, where &quot;#&quot; represents the raster image number from the HDF file, &quot;@&quot; represents the x-dimension of the raster image, and &quot;%&quot; represents the y-dimension of the raster image. For each palette file, the file name is given the extensions &quot;.#&quot;, where &quot;#&quot; represents the palette number from the HDF format file.</p>
<p>If no name is given for the raster image file, the default name &quot;img.#.@.%&quot; is assigned, where &quot;#&quot;, &quot;@&quot;, and &quot;%&quot; are as defined in the preceding paragraph. The default name for a palette file is &quot;pal.#&quot;.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-i</b></dt> 
<dd>Execute the program in interactive mode.</dd> 
<dt><b>-v</b></dt> 
<dd>Execute in verbose mode. Display diagnostic messages during the session.</dd> 
<dt><b>-r</b><i> raster-image-file</i></dt> 
<dd>Specify the name of the raster image file.</dd> 
<dt><b>-p</b><i> pallette-file</i></dt> 
<dd>Specify the name of the palette file.</dd>
</dl> <h2>EXAMPLES</h2>
<p>A file named &quot;denm.hdf&quot; contains three 512 x 256 raster images and three palettes. To store these images and palettes in separate raster image and palette files, use the following hdftor8 command:</p>
<pre>        hdftor8 denm.hdf
</pre>
<p>Six files are created, named &quot;img1.512.256&quot;, &quot;img2.512.256&quot;, &quot;img3.512.256&quot;, &quot;pal.1&quot;, &quot;pal.2&quot;, and &quot;pal.3&quot;.</p> <h2>SEE ALSO</h2>
<p><b>r8tohdf</b>(1), <b>hdf</b>(5)</p>

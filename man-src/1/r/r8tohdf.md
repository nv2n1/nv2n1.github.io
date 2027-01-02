---
title: "r8tohdf(1)"
name: "r8tohdf"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r8tohdf/"
description: "r8tohdf – convert 8-bit raster images to HDF format"
---

<p>r8tohdf – convert 8-bit raster images to HDF format</p> <h2>SYNOPSIS</h2>
<pre><code>r8tohdf [number-of-rows number-of-columns] output-filename [-p palette-filename] [-c] [-r] [-i] raw-raster-image-filename-1, raw-raster-image-filename-2, ...</code></pre><h2>DESCRIPTION</h2>
<p><b>r8tohdf</b> converts a set of raw raster images to the HDF RIS8 format and writes them to a file.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-p</b><i> pallette-file</i></dt> 
<dd>Specify the name of the palette file.</dd> 
<dt><b>-c</b></dt> 
<dd>Run length coding. Compress the output data using run-length encoding.</dd> 
<dt><b>-i</b></dt> 
<dd>IMCOMP Compression. Compress the output data using the IMCOMP method.</dd> 
<dt><b>-r</b></dt> 
<dd>No Compression. Apply no compression to the output data. (the default).</dd>
</dl> <h2>EXAMPLES</h2>
<p>A file named &quot;rawras&quot; contains a 256 x 512-byte raw raster image, and its palette is stored in a file name &quot;mypal&quot;. To convert the information in these files to an RIS8 without compression and store the RIS8 in a file named &quot;ras.hdf&quot;, enter the following r8tohdf command:</p>
<pre>  r8tohdf 256 512 ras.hdf -p mypal rawras
</pre>
<p>A 800 x 1000-byte raw raster image is stored in a file named &quot;bigpic&quot;. This data must be converted to a RIS8 without a palette, compressing it using run-length encoding, then stored in a file named &quot;bigpic.hdf&quot;. The following command will do this:</p>
<pre>  r8tohdf 800 1000 bigpic.hdf -c bigpic
</pre>
<p>A 300 x 400 raw raster image is contained in each of the files named &quot;pic1&quot;, &quot;pic2&quot;, and &quot;pic3&quot;. To convert all three files to RIS8s, compress them using the IMCOMP method, and store them in a file named &quot;pic.hdf&quot;, enter</p>
<pre>  r8tohdf 300 400 pic.hdf -i pic1 pic2 pic3
</pre>
<p>Different types of raster image data are to be stored in a file named &quot;ras.hdf&quot;. The image data in the file &quot;rawras1&quot; will be stored without a palette. The image data sets from the file named &quot;rawras2&quot; are to be stored with a palette extracted from a file named &quot;mypal&quot;. The images from the &quot;rawras1&quot; and &quot;rawras2&quot; files are to be compressed using run-length encoding, and the image in the &quot;rawras3&quot; file is not to be compressed. The size of all images are 256 x 512 bytes. The following command is used to do this:</p>
<pre>  r8tohdf 256 512 ras.hdf -c rawras1 -p mypal rawras2 -r rawras3
</pre> <h2>SEE ALSO</h2>
<p><b>hdftor8</b>(1), <b>hdf</b>(5)</p>

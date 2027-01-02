---
title: "pnginfo(1)"
name: "pnginfo"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pnginfo/"
description: "pnginfo – display information on the PNG files named"
---

<p>pnginfo – display information on the PNG files named</p> <h2>SYNOPSIS</h2>
<pre><code> pnginfo [-t] [-d] [-D] &lt;filenames&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This command dumps information about the PNG files named on the command line. This command's output is based on the output of the <b>tiffinfo</b> command, which is part of the <b>libtiff</b> distribution. Each line output by the command represents a value that has been set within the PNG file.</p>
<p>The <b>-t</b> command line option forces pnginfo to use <b>libtiff</b> <b>tiffinfo</b> style labels, instead of the more relevant png names. The <b>-d</b> command line option dumps the bitmap contained by the image to standard out, whilst the <b>-D</b> command merely checks that the image bitmap could be extracted from the file. If nothing is reported by <b>-D</b>, then there was no error.</p>
<p>The format for the output bitmaps is hexadecimal, with each pixel presented as a triple -- for instance [red green blue]. This means that paletted images et cetera will have their bitmaps expanded before display.</p> <h2>RETURNS</h2>
<p>0 success</p>
<p>1 error</p> <h2>EXAMPLE</h2>
<pre>pnginfo -t toucan.png basn3p02.png basn6a16.png toucan.png...
 Image Width: 162 Image Length: 150
 Bits/Sample: 8
 Samples/Pixel: 1
 Pixel Depth: 8
 Colour Type (Photometric Interpretation): PALETTED COLOUR with alpha (256 colours, 256 transparent) 
 Image filter: Single row per byte filter 
 Interlacing: Adam7 interlacing 
 Compression Scheme: Deflate method 8, 32k window
 Resolution: (not specified)
 FillOrder: msb-to-lsb
 Byte Order: Network (Big Endian)
 Number of text strings: 0 of 0
basn3p02.png...
 Image Width: 32 Image Length: 32
 Bits/Sample: 2
 Samples/Pixel: 1
 Pixel Depth: 2
 Colour Type (Photometric Interpretation): PALETTED COLOUR (4 colours, 0 transparent) 
 Image filter: Single row per byte filter 
 Interlacing: No interlacing 
 Compression Scheme: Deflate method 8, 32k window
 Resolution: (not specified)
 FillOrder: msb-to-lsb
 Byte Order: Network (Big Endian)
 Number of text strings: 0 of 0
basn6a16.png...
 Image Width: 32 Image Length: 32
 Bits/Sample: 16
 Samples/Pixel: 4
 Pixel Depth: 64
 Colour Type (Photometric Interpretation): RGB with alpha channel 
 Image filter: Single row per byte filter 
 Interlacing: No interlacing 
 Compression Scheme: Deflate method 8, 32k window
 Resolution: (not specified)
 FillOrder: msb-to-lsb
 Byte Order: Network (Big Endian)
 Number of text strings: 0 of 0</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-tiffinfo/">tiffinfo</a>(1) pngchunkdesc(1) pngcp(1)</p> <h2>VERSION</h2>
<p>This documentation is for <b>pngtools</b> 1.0.</p> <h2>AUTHOR</h2>
<p><b>pngtools</b> was written by Michael Still and is released under the GNU GPL. The project is hosted at https://github.com/mikalstill/pngtools.</p> <h2>BUGS</h2>
<p>Please report bugs at https://github.com/mikalstill/pngtools/issues.</p>

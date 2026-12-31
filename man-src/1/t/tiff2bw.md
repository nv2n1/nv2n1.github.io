---

title: "tiff2bw(1)"
name: "tiff2bw"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tiff2bw/"
description: "tiff2bw – convert a color TIFF image to greyscale"
---

<p>tiff2bw – convert a color TIFF image to greyscale</p> <h2>SYNOPSIS</h2>
<pre><code>tiff2bw [ options ] input.tif output.tif</code></pre><h2>DESCRIPTION</h2>
<p><b>tiff2bw</b> converts an RGB or Palette color TIFF image to a greyscale image by combining percentages of the red, green, and blue channels. By default, output samples are created by taking 28% of the red channel, 59% of the green channel, and 11% of the blue channel. To alter these percentages, the <b>-R</b>, <b>-G</b>, and <b>-B</b> options may be used.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-c compress</b></dt> 
<dd>Specify a compression scheme to use when writing image data: <b>-c none</b> for no compression, <b>-c packbits</b> for the PackBits compression algorithm, <b>-c zip</b> for the Deflate compression algorithm, <b>-c g3</b> for the CCITT Group 3 compression algorithm, <b>-c g4</b> for the CCITT Group 4 compression algorithm, <b>-c lzw</b> for Lempel-Ziv &amp; Welch (the default).</dd>
</dl><dl> 
<dt><b>-r striprows</b></dt> 
<dd>Write data with a specified number of rows per strip; by default the number of rows/strip is selected so that each strip is approximately 8 kilobytes.</dd>
</dl><dl> 
<dt><b>-R redperc</b></dt> 
<dd>Specify the percentage of the red channel to use (default 28).</dd>
</dl><dl> 
<dt><b>-G greenperc</b></dt> 
<dd>Specify the percentage of the green channel to use (default 59).</dd>
</dl><dl> 
<dt><b>-B blueperc</b></dt> 
<dd>Specify the percentage of the blue channel to use (default 11).</dd>
</dl><h2>SEE ALSO</h2>
<p>pal2rgb (1), tiffinfo (1), tiffcp (1), tiffmedian (1), libtiff (3tiff),</p> <h2>Author</h2>
<p>LibTIFF contributors</p> <h2>Copyright</h2>
<p>1988-2025, LibTIFF contributors</p>

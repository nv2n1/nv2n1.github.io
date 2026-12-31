---

title: "tiff2rgba(1)"
name: "tiff2rgba"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tiff2rgba/"
description: "tiff2rgba – convert a TIFF image to RGBA color space"
---

<p>tiff2rgba – convert a TIFF image to RGBA color space</p> <h2>SYNOPSIS</h2>
<pre><code>tiff2rgba [ options ] input.tif output.tif</code></pre><h2>DESCRIPTION</h2>
<p><b>tiff2rgba</b> converts a wide variety of TIFF images into an RGBA TIFF image. This includes the ability to translate different color spaces and photometric interpretation into RGBA, support for alpha blending, and translation of many different bit depths into a 32bit RGBA image.</p>
<p>Internally this program is implemented using the <b>TIFFReadRGBAImage()</b> function, and it suffers any limitations of that function. This includes limited support for &gt; 8 <b>BitsPerSample</b> images, and flaws with some esoteric combinations of <b>BitsPerSample</b>, photometric interpretation, block organization and planar configuration.</p>
<p>The generated images are stripped images with four samples per pixel (red, green, blue and alpha) or if the <b>-n</b> flag is used, three samples per pixel (red, green, and blue). The resulting images are always planar configuration contiguous. For this reason, this program is a useful utility for transform exotic TIFF files into a form ingestible by almost any TIFF supporting software.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-c</b></dt> 
<dd>Specify a compression scheme to use when writing image data: <b>-c none</b> for no compression (the default), <b>-c packbits</b> for the PackBits compression algorithm, <b>-c zip</b> for the Deflate compression algorithm, <b>-c jpeg</b> for the JPEG compression algorithm, and <b>-c lzw</b> for Lempel-Ziv &amp; Welch.</dd>
</dl><dl> 
<dt><b>-r striprows</b></dt> 
<dd>Write data with a specified number of rows per strip; by default the number of rows/strip is selected so that each strip is approximately 8 kilobytes.</dd>
</dl><dl> 
<dt><b>-b</b></dt> 
<dd>Process the image one block (strip/tile) at a time instead of by reading the whole image into memory at once. This may be necessary for very large images on systems with limited RAM.</dd>
</dl><dl> 
<dt><b>-n</b></dt> 
<dd>Drop the alpha component from the output file, producing a pure RGB file. Currently this does not work if the <b>-b</b> flag is also in effect.</dd>
</dl><dl> 
<dt><b>-B</b></dt> 
<dd>Use this value as the background when doing alpha compositing (dropping the alpha component).</dd>
</dl><dl> 
<dt><b>-M size</b></dt> 
<dd>Set maximum memory allocation size (in MiB). The default is 256MiB. Set to 0 to disable the limit.</dd>
</dl><h2>SEE ALSO</h2>
<p>tiff2bw (1), TIFFReadRGBAImage (3tiff), libtiff (3tiff),</p> <h2>Author</h2>
<p>LibTIFF contributors</p> <h2>Copyright</h2>
<p>1988-2025, LibTIFF contributors</p>

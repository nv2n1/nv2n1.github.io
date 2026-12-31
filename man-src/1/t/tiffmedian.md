---

title: "tiffmedian(1)"
name: "tiffmedian"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tiffmedian/"
description: "tiffmedian – apply the median cut algorithm to data in a TIFF file"
---

<p>tiffmedian – apply the median cut algorithm to data in a TIFF file</p> <h2>SYNOPSIS</h2>
<pre><code>tiffmedian [ options ] input.tif output.tif</code></pre><h2>DESCRIPTION</h2>
<p><b>tiffmedian</b> applies the median cut algorithm to an RGB image in <i>input.tif</i> to generate a palette image that is written to <i>output.tif</i>. The generated colormap has, by default, 256 entries. The image data is quantized by mapping each pixel to the closest color values in the colormap.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-c</b></dt> 
<dd>Specify the compression to use for data written to the output file: <b>-c none</b> for no compression, <b>-c packbits</b> for PackBits compression, <b>-c lzw</b> for Lempel-Ziv &amp; Welch compression, <b>-c zip</b> for Deflate compression. <p>By default <b>tiffmedian</b> will compress data according to the value of the <b>Compression</b> tag found in the source file.</p> <p>LZW compression can be specified together with a <b>predictor</b> value. A predictor value of 2 causes each scanline of the output image to undergo horizontal differencing before it is encoded; a value of 1 forces each scanline to be encoded without differencing. LZW-specific options are specified by appending a <b>:</b>-separated list to the <b>lzw</b> option; e.g. <b>-c lzw:2</b> for LZW compression with horizontal differencing.</p> </dd>
</dl><dl> 
<dt><b>-C</b></dt> 
<dd>Specify the number of entries to use in the generated colormap. By default all 256 entries/colors are used.</dd>
</dl><dl> 
<dt><b>-f</b></dt> 
<dd>Apply Floyd-Steinberg dithering before selecting a colormap entry.</dd>
</dl><dl> 
<dt><b>-r</b></dt> 
<dd>Specify the number of rows (scanlines) in each strip of data written to the output file. By default, <b>tiffmedian</b> attempts to set the rows/strip that no more than 8 kilobytes of data appear in a strip.</dd>
</dl><h2>NOTES</h2>
<p>This program is derived from Paul Heckbert's <b>median</b> program.</p> <h2>SEE ALSO</h2>
<p>pal2rgb (1), tiffinfo (1), tiffcp (1), tiffcmp (1), libtiff (3tiff),</p>
<p><b>&quot;Color Image Quantization for Frame Buffer Display&quot;</b>, Paul Heckbert, SIGGRAPH proceedings, 1982, pp. 297-307.</p> <h2>Author</h2>
<p>LibTIFF contributors</p> <h2>Copyright</h2>
<p>1988-2025, LibTIFF contributors</p>

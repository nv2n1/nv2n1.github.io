---
title: "TIFFReadRGBAImage(3)"
name: "tiffreadrgbaimage"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tiffreadrgbaimage/"
description: "TIFFReadRGBAImage – read and decode an image into a fixed-format raster"
---

<p>TIFFReadRGBAImage – read and decode an image into a fixed-format raster</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tiffio.h&gt;</code></pre><dl> 
<dt><b>TIFFGetR(abgr)</b></dt> 
<dd>((abgr)&amp;0xff)</dd>
</dl><dl> 
<dt><b>TIFFGetG(abgr)</b></dt> 
<dd>(((abgr) &gt;&gt; 8) &amp; 0xff)</dd>
</dl><dl> 
<dt><b>TIFFGetB(abgr)</b></dt> 
<dd>(((abgr) &gt;&gt; 16) &amp; 0xff)</dd>
</dl><dl> 
<dt><b>TIFFGetA(abgr)</b></dt> 
<dd>(((abgr) &gt;&gt; 24) &amp; 0xff)</dd>
</dl><dl> 
<dt><b>int TIFFReadRGBAImage(TIFF *tif, uint32_t width, uint32_t height, uint32_t *raster, int stopOnError)</b></dt> 

</dl><dl> 
<dt><b>int TIFFReadRGBAImageOriented(TIFF *tif, uint32_t width, uint32_t height, uint32_t *raster, int orientation, int stopOnError)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>TIFFReadRGBAImage()</b> reads a strip- or tile-based image into memory, storing the result in the user supplied <i>raster</i>. The raster is assumed to be an array of <i>width</i> × <i>height</i> 32-bit entries, where <i>width</i> must be less than or equal to the width of the image (<i>height</i> may be any non-zero size). If the raster dimensions are smaller than the image, the image data is cropped to the raster bounds. If the raster height is greater than that of the image, then the image data are placed in the lower part of the raster. (Note that the raster is assume to be organized such that the pixel at location (<i>x</i>, <i>y</i>) is <i>raster</i> [ <i>y</i> × <i>width</i> + <i>x</i> ]; with the raster origin in the lower-left hand corner.)</p>
<p><b>TIFFReadRGBAImageOriented()</b> works like <b>TIFFReadRGBAImage()</b> except that the user can specify the raster origin position with the <i>orientation</i> parameter. Four orientations are supported:</p> <ul> <li><b>ORIENTATION_TOPLEFT</b>: origin in top-left corner,</li> <li><b>ORIENTATION_TOPRIGHT</b>: origin in top-right corner,</li> <li><b>ORIENTATION_BOTLEFT</b>: origin in bottom-left corner</li> <li><b>ORIENTATION_BOTRIGHT</b>: origin in bottom-right corner.</li>
</ul><p>If you choose <b>ORIENTATION_BOTLEFT</b>, the result will be the same as returned by the <b>TIFFReadRGBAImage()</b>.</p>
<p>Raster pixels are 8-bit packed red, green, blue, alpha samples. The macros <b>TIFFGetR</b>, <b>TIFFGetG</b>, <b>TIFFGetB</b>, and <b>TIFFGetA</b> should be used to access individual samples. Images without Associated Alpha matting information have a constant Alpha of 1.0 (255).</p>
<p><b>TIFFReadRGBAImage()</b> converts non-8-bit images by scaling sample values. Palette, grayscale, bilevel, CMYK, and YCbCr images are converted to RGB transparently. Raster pixels are returned uncorrected by any colorimetry information present in the directory.</p>
<p>The parameter <i>stopOnError</i> specifies how to act if an error is encountered while reading the image. If <i>stopOnError</i> is non-zero, then an error will terminate the operation; otherwise <b>TIFFReadRGBAImage()</b> will continue processing data until all the possible data in the image have been requested.</p> <h2>NOTES</h2>
<p><b>IFFReadRGBAImage()</b> is just a wrapper around the more general TIFFRGBAImage facilities.</p>
<p>For general notes see TIFFRGBImage notes.</p> <h2>RETURN VALUES</h2>
<p>1 is returned if the image was successfully read and converted. Otherwise, 0 is returned if an error was encountered and <i>stopOnError</i> is zero.</p> <h2>DIAGNOSTICS</h2>
<p>All error messages are directed to the <b>TIFFErrorExtR()</b> routine.</p>
<p><b>&quot;Sorry, can not handle %d-bit pictures&quot;</b>:</p> <p>The image had <b>BitsPerSample</b> other than 1, 2, 4, 8, or 16.</p><p><b>&quot;Sorry, can not handle %d-channel images&quot;</b>:</p> <p>The image had <b>SamplesPerPixel</b> other than 1, 3, or 4.</p><p><b>Missing needed &quot;PhotometricInterpretation&quot; tag</b>:</p> <p>The image did not have a tag that describes how to display the data.</p><p><b>No &quot;PhotometricInterpretation&quot; tag, assuming RGB</b>:</p> <p>The image was missing a tag that describes how to display it, but because it has 3 or 4 samples/pixel, it is assumed to be RGB.</p><p><b>No &quot;PhotometricInterpretation&quot; tag, assuming min-is-black</b>:</p> <p>The image was missing a tag that describes how to display it, but because it has 1 sample/pixel, it is assumed to be a grayscale or bilevel image.</p><p><b>&quot;No space for photometric conversion table&quot;</b>:</p> <p>There was insufficient memory for a table used to convert image samples to 8-bit RGB.</p><p><b>Missing required &quot;Colormap&quot; tag</b>:</p> <p>A Palette image did not have a required <b>Colormap</b> tag.</p><p><b>&quot;No space for tile buffer&quot;</b>:</p> <p>There was insufficient memory to allocate an i/o buffer.</p><p><b>&quot;No space for strip buffer&quot;</b>:</p> <p>There was insufficient memory to allocate an i/o buffer.</p><p><b>&quot;Can not handle format&quot;</b>:</p> <p>The image has a format (combination of <b>BitsPerSample</b>, <b>SamplesPerPixel</b>, and <b>PhotometricInterpretation</b>) that <b>TIFFReadRGBAImage()</b> can not handle.</p><p><b>&quot;No space for B&amp;W mapping table&quot;</b>:</p> <p>There was insufficient memory to allocate a table used to map grayscale data to RGB.</p><p><b>&quot;No space for Palette mapping table&quot;</b>:</p> <p>There was insufficient memory to allocate a table used to map data to 8-bit RGB.</p><h2>SEE ALSO</h2>
<p>TIFFOpen (3tiff), TIFFRGBAImage (3tiff), TIFFReadRGBAStrip (3tiff), TIFFReadRGBATile (3tiff), libtiff (3tiff)</p> <h2>Author</h2>
<p>LibTIFF contributors</p> <h2>Copyright</h2>
<p>1988-2025, LibTIFF contributors</p>

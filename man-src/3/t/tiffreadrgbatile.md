---
title: "TIFFReadRGBATile(3)"
name: "tiffreadrgbatile"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tiffreadrgbatile/"
description: "TIFFReadRGBATile – read and decode an image tile into a fixed-format raster"
---

<p>TIFFReadRGBATile – read and decode an image tile into a fixed-format raster</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tiffio.h&gt;</code></pre><dl> 
<dt><b>int TIFFReadRGBATile(TIFF *tif, uint32_t x, uint32_t y, uint32_t *raster)</b></dt> 

</dl><dl> 
<dt><b>int TIFFReadRGBATileExt(TIFF *tif, uint32_t col, uint32_t row, uint32_t *raster, int stop_on_error)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>TIFFReadRGBATile()</b> reads a single tile of a tile-based image into memory, storing the result in the user supplied RGBA <i>raster</i>. The raster is assumed to be an array of <b>TileWidth</b> × <b>TileLength</b> 32-bit entries, where <b>TileWidth</b> is the width of a tile (<b>TIFFTAG_TILEWIDTH</b>) and <b>TileLength</b> is the height of a tile (<b>TIFFTAG_TILELENGTH</b>).</p>
<p><b>TIFFReadRGBATileExt()</b> provides the parameter <i>stop_on_error</i>. Its behaviour is described at TIFFReadRGBAImage.</p>
<p>The <i>x</i> and <i>y</i> values are the offsets from the top left corner to the top left corner of the tile to be read. They must be an exact multiple of the tile width and length.</p>
<p>Note that the raster is assume to be organized such that the pixel at location (<i>x</i>, <i>y</i>) is <i>raster</i> [ <i>y</i> × <i>width</i> + <i>x</i> ]; with the raster origin in the <i>lower-left hand corner</i> of the tile. That is bottom to top organization. Edge tiles which partly fall off the image will be filled out with appropriate zeroed areas.</p>
<p>Raster pixels are 8-bit packed red, green, blue, alpha samples. The macros <b>TIFFGetR</b>, <b>TIFFGetG</b>, <b>TIFFGetB</b>, and <b>TIFFGetA</b> should be used to access individual samples. Images without Associated Alpha matting information have a constant Alpha of 1.0 (255).</p>
<p>See the TIFFRGBAImage page for more details on how various image types are converted to RGBA values.</p> <h2>NOTES</h2>
<p><b>TIFFReadRGBATile()</b> is just a wrapper around the more general TIFFRGBAImage facilities. It's main advantage over the similar <b>TIFFReadRGBAImage()</b> function is that for large images a single buffer capable of holding the whole image doesn't need to be allocated, only enough for one tile. The <b>TIFFReadRGBAStrip()</b> function does a similar operation for stripped images.</p>
<p>For general notes see TIFFRGBImage notes.</p> <h2>RETURN VALUES</h2>
<p>1 is returned if the image was successfully read and converted. Otherwise, 0 is returned if an error was encountered.</p> <h2>DIAGNOSTICS</h2>
<p>All error messages are directed to the <b>TIFFErrorExtR()</b> routine.</p>
<p><b>&quot;Sorry, can not handle %d-bit pictures&quot;</b>:</p> <p>The image had <b>BitsPerSample</b> other than 1, 2, 4, 8, or 16.</p><p><b>&quot;Sorry, can not handle %d-channel images&quot;</b>:</p> <p>The image had <b>SamplesPerPixel</b> other than 1, 3, or 4.</p><p><b>Missing needed &quot;PhotometricInterpretation&quot; tag</b>:</p> <p>The image did not have a tag that describes how to display the data.</p><p><b>No &quot;PhotometricInterpretation&quot; tag, assuming RGB</b>:</p> <p>The image was missing a tag that describes how to display it, but because it has 3 or 4 samples/pixel, it is assumed to be RGB.</p><p><b>No &quot;PhotometricInterpretation&quot; tag, assuming min-is-black</b>:</p> <p>The image was missing a tag that describes how to display it, but because it has 1 sample/pixel, it is assumed to be a grayscale or bilevel image.</p><p><b>&quot;No space for photometric conversion table&quot;</b>:</p> <p>There was insufficient memory for a table used to convert image samples to 8-bit RGB.</p><p><b>Missing required &quot;Colormap&quot; tag</b>:</p> <p>A Palette image did not have a required <b>Colormap</b> tag.</p><p><b>&quot;No space for tile buffer&quot;</b>:</p> <p>There was insufficient memory to allocate an i/o buffer.</p><p><b>&quot;No space for strip buffer&quot;</b>:</p> <p>There was insufficient memory to allocate an i/o buffer.</p><p><b>&quot;Can not handle format&quot;</b>:</p> <p>The image has a format (combination of <b>BitsPerSample</b>, <b>SamplesPerPixel</b>, and <b>PhotometricInterpretation</b>) that <b>TIFFReadRGBAImage()</b> can not handle.</p><p><b>&quot;No space for B&amp;W mapping table&quot;</b>:</p> <p>There was insufficient memory to allocate a table used to map grayscale data to RGB.</p><p><b>&quot;No space for Palette mapping table&quot;</b>:</p> <p>There was insufficient memory to allocate a table used to map data to 8-bit RGB.</p><h2>SEE ALSO</h2>
<p>TIFFOpen (3tiff), TIFFRGBAImage (3tiff), TIFFReadRGBAImage (3tiff), TIFFReadRGBAStrip (3tiff), libtiff (3tiff)</p> <h2>Author</h2>
<p>LibTIFF contributors</p> <h2>Copyright</h2>
<p>1988-2025, LibTIFF contributors</p>

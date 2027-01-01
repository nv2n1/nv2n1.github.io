---
title: "TIFFRGBAImage(3)"
name: "tiffrgbaimage"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tiffrgbaimage/"
description: "TIFFRGBAImage – read and decode an image into a raster"
---

<p>TIFFRGBAImage – read and decode an image into a raster</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tiffio.h&gt;</code></pre><dl> 
<dt><b>typedef unsigned char TIFFRGBValue</b></dt> 

</dl><dl> 
<dt><b>typedef struct _TIFFRGBAImage TIFFRGBAImage</b></dt> 

</dl><dl> 
<dt><b>int TIFFRGBAImageOK(TIFF *tif, char emsg[1024])</b></dt> 

</dl><dl> 
<dt><b>int TIFFRGBAImageBegin(TIFFRGBAImage *img, TIFF *tif, int stopOnError, char emsg[1024])</b></dt> 

</dl><dl> 
<dt><b>int TIFFRGBAImageGet(TIFFRGBAImage *img, uint32_t *raster, uint32_t width, uint32_t height)</b></dt> 

</dl><dl> 
<dt><b>void TIFFRGBAImageEnd(TIFFRGBAImage *img)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p>The routines described here provide a high-level interface through which TIFF images may be read into memory. Images may be strip- or tile-based and have a variety of different characteristics: bits/sample, samples/pixel, photometric, orientation, etc. Decoding state is encapsulated in a <b>TIFFRGBAImage</b> structure making it possible to capture state for multiple images and quickly switch between them. The target raster format can be customized to a particular application's needs by installing custom routines that manipulate image data according to application requirements.</p>
<p>The default usage for these routines is:</p> <ul> <li>check if an image can be processed using <b>TIFFRGBAImageOK()</b></li> <li>construct a decoder state block using <b>TIFFRGBAImageBegin()</b></li> <li>read and decode an image into a target raster using <b>TIFFRGBAImageGet()</b>, and then</li> <li>release resources using <b>TIFFRGBAImageEnd()</b></li>
</ul><p><b>TIFFRGBAImageGet()</b> can be called multiple times to decode an image using different state parameters. If multiple images are to be displayed and there is not enough space for each of the decoded rasters, multiple state blocks can be managed and then calls can be made to <b>TIFFRGBAImageGet()</b> as needed to display an image.</p>
<p>The generated raster is assumed to be an array of <i>width</i> × <i>height</i> 32-bit entries, where <i>width</i> must be less than or equal to the width of the image (<i>height</i> may be any non-zero size). If the raster dimensions are smaller than the image, the image data is cropped to the raster bounds. If the raster height is greater than that of the image, then the image data are placed in the lower part of the raster. (Note that the raster is assumed to be organized such that the pixel at location (<i>x</i>, <i>y</i>) is <i>raster</i> [ <i>y</i> × <i>width</i> + <i>x</i> ]; with the raster origin in the <i>lower-left hand corner</i>.)</p>
<p>Raster pixels are 8-bit packed red, green, blue, alpha samples. The macros <b>TIFFGetR</b>, <b>TIFFGetG</b>, <b>TIFFGetB</b>, and <b>TIFFGetA</b> should be used to access individual samples. Images without Associated Alpha matting information have a constant Alpha of 1.0 (255).</p>
<p><b>TIFFRGBAImageGet()</b> converts non-8-bit images by scaling sample values. Palette, grayscale, bilevel, CMYK, and YCbCr images are converted to RGB transparently. Raster pixels are returned uncorrected by any colorimetry information present in the directory.</p>
<p>The parameter <i>stopOnError</i> specifies how to act if an error is encountered while reading the image. If <i>stopOnError</i> is non-zero, then an error will terminate the operation; otherwise <b>TIFFRGBAImageGet()</b> will continue processing data until all the possible data in the image have been requested.</p> <h2>ALTERNATE RASTER FORMATS</h2>
<p>To use the core support for reading and processing TIFF images, but write the resulting raster data in a different format one need only override the &quot;put methods&quot; used to store raster data. These methods are defined in the <b>TIFFRGBAImage</b> structure and initially setup by <b>TIFFRGBAImageBegin()</b> to point to routines that pack raster data in the default ABGR pixel format. Two different routines are used according to the physical organization of the image data in the file: <b>PlanarConfiguration</b> = 1 (packed samples), and <b>PlanarConfiguration</b> = 2 (separated samples). Note that this mechanism can be used to transform the data before storing it in the raster. For example one can convert data to colormap indices for display on a colormap display.</p> <h2>SIMULTANEOUS RASTER STORE AND DISPLAY</h2>
<p>It is simple to display an image as it is being read into memory by overriding the put methods as described above for supporting alternate raster formats. Simply keep a reference to the default put methods setup by <b>TIFFRGBAImageBegin()</b> and then invoke them before or after each display operation. For example, the tiffgt utility uses the following put method to update the display as the raster is being filled:</p> 
<pre>static void
putContigAndDraw(TIFFRGBAImage* img, uint32_t* raster,
    uint32_t x, uint32_t y, uint32_t w, uint32_t h,
    int32_t fromskew, int32_t toskew,
    unsigned char* cp)
{
    (*putContig)(img, raster, x, y, w, h, fromskew, toskew, cp);
    if (x+w == width) {
        w = width;
        if (img-&gt;orientation == ORIENTATION_TOPLEFT)
            lrectwrite(0, y-(h-1), w-1, y, raster-x-(h-1)*w);
        else
            lrectwrite(0, y, w-1, y+h-1, raster);
    }
}
</pre>
<p>(the original routine provided by the library is saved in the variable <b>putContig</b>.)</p> <h2>SUPPORTING ADDITIONAL TIFF FORMATS</h2>
<p>The <b>TIFFRGBAImage()</b> routines support the most commonly encountered flavors of TIFF. It is possible to extend this support by overriding the &quot;get method&quot; invoked by <b>TIFFRGBAImageGet()</b> to read TIFF image data. Details of doing this are a bit involved, it is best to make a copy of an existing get method and modify it to suit the needs of an application.</p> <h2>NOTES</h2>
<p>In C++ the <i>stopOnError</i> parameter defaults to 0.</p>
<p><b>SamplesPerPixel</b> must be either 1, 2, 4, 8, or 16 bits. Colorimetric samples/pixel must be either 1, 3, or 4 (i.e. <b>SamplesPerPixel</b> minus <b>ExtraSamples</b>).</p>
<p>Palette image colormaps that appear to be incorrectly written as 8-bit values are automatically scaled to 16-bits.</p>
<p>Within the <b>TIFFRGBAImage</b> structure the TIFF orientation and also the required orientation in the raster can be defined. However, the lower level <b>TIFFRGBAImageGet()</b> functions - also called by <b>TIFFReadRGBAImage()</b> and <b>TIFFReadRGBAImageOriented()</b> - can mirror the image orientations across both axes, but cannot rotate them. Therefore, images with a TIFF orientation of 5 (LeftTop) to 8 (LeftBottom) are not stored correctly in the raster, as this would require an additional rotation of 90 degrees and an exchange of width and height dimension.</p>
<p>If an alpha channel is used in an image, there are two common representations that are available: straight (unassociated) alpha and premultiplied (associated) alpha, which is specified by the value of ExtraSamples tag. For files with unassociated alpha, the <b>TIFFRGBAImage()</b> reading routines multiply the RGB values by the alpha channel values before saving them in the raster. The other TIFFReadxxx (like <b>TIFFReadScanline()</b>) functions do not do this.</p> <h2>RETURN VALUES</h2>
<p>All routines return 1 if the operation was successful. Otherwise, 0 is returned if an error was encountered and <i>stopOnError</i> is zero.</p> <h2>DIAGNOSTICS</h2>
<p>All error messages are directed to the <b>TIFFErrorExtR()</b> routine.</p>
<p><b>&quot;Sorry, can not handle %d-bit pictures&quot;</b>:</p> <p>The image had <b>BitsPerSample</b> other than 1, 2, 4, 8, or 16.</p><p><b>&quot;Sorry, can not handle %d-channel images&quot;</b>:</p> <p>The image had <b>SamplesPerPixel</b> other than 1, 3, or 4.</p><p><b>Missing needed &quot;PhotometricInterpretation&quot; tag</b>:</p> <p>The image did not have a tag that describes how to display the data.</p><p><b>No &quot;PhotometricInterpretation&quot; tag, assuming RGB</b>:</p> <p>The image was missing a tag that describes how to display it, but because it has 3 or 4 samples/pixel, it is assumed to be RGB.</p><p><b>No &quot;PhotometricInterpretation&quot; tag, assuming min-is-black</b>:</p> <p>The image was missing a tag that describes how to display it, but because it has 1 sample/pixel, it is assumed to be a grayscale or bilevel image.</p><p><b>&quot;No space for photometric conversion table&quot;</b>:</p> <p>There was insufficient memory for a table used to convert image samples to 8-bit RGB.</p><p><b>Missing required &quot;Colormap&quot; tag</b>:</p> <p>A Palette image did not have a required <b>Colormap</b> tag.</p><p><b>&quot;No space for tile buffer&quot;</b>:</p> <p>There was insufficient memory to allocate an i/o buffer.</p><p><b>&quot;No space for strip buffer&quot;</b>:</p> <p>There was insufficient memory to allocate an i/o buffer.</p><p><b>&quot;Can not handle format&quot;</b>:</p> <p>The image has a format (combination of <b>BitsPerSample</b>, <b>SamplesPerPixel</b> and <b>PhotometricInterpretation</b>) that can not be handled.</p><p><b>&quot;No space for B&amp;W mapping table&quot;</b>:</p> <p>There was insufficient memory to allocate a table used to map grayscale data to RGB.</p><p><b>&quot;No space for Palette mapping table&quot;</b>:</p> <p>There was insufficient memory to allocate a table used to map data to 8-bit RGB.</p><h2>SEE ALSO</h2>
<p>TIFFOpen (3tiff), TIFFReadRGBAImage (3tiff), TIFFReadRGBAStrip (3tiff), TIFFReadRGBATile (3tiff), TIFFcolor (3tiff), libtiff (3tiff)</p> <h2>Author</h2>
<p>LibTIFF contributors</p> <h2>Copyright</h2>
<p>1988-2025, LibTIFF contributors</p>

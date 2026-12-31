---

title: "raw2tiff(1)"
name: "raw2tiff"
section: "1"
letter: "r"
url: "/docs/linux/man/1-raw2tiff/"
description: "raw2tiff – create a TIFF file from a raw data file"
---

<p>raw2tiff – create a TIFF file from a raw data file</p> <h2>SYNOPSIS</h2>
<pre><code>raw2tiff [ options ] *input.raw output.tif</code></pre><h2>DESCRIPTION</h2>
<p><b>raw2tiff</b> converts a raw byte sequence into TIFF. By default, the TIFF image is created with data samples packed (<b>PlanarConfiguration=1</b>), compressed with the PackBits algorithm (<b>Compression=32773</b>), and with each strip no more than 8 kilobytes. These characteristics can overridden, or explicitly specified with the options described below.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-H number</b></dt> 
<dd>Size of input image file header in bytes (0 by default). This amount of data just will be skipped from the start of file while reading.</dd>
</dl><dl> 
<dt><b>-w number</b></dt> 
<dd>Width of input image in pixels (can be guessed, see Guessing the image geometry below).</dd>
</dl><dl> 
<dt><b>option</b></dt> 
<dd>-b number <p>number of bands in input image (1 by default).</p> </dd>
</dl><dl> 
<dt><b>-d datatype</b></dt> 
<dd>type of samples in input image, where <i>datatype</i> may be one of: <table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Data type</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">byte</td> <td>8-bit unsigned integer (default)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">short</td> <td>16-bit unsigned integer</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">long</td> <td>32-bit unsigned integer</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">sbyte</td> <td>8-bit signed integer</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">sshort</td> <td>16-bit signed integer</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">slong</td> <td>32-bit signed integer</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">float</td> <td>32-bit IEEE floating point</td> </tr> <tr> <td style="border-right-style: solid;">double</td> <td>64-bit IEEE floating point</td> </tr> </table> </dd>
</dl><dl> 
<dt><b>-i config</b></dt> 
<dd>type of sample interleaving in input image, where <i>config</i> may be one of: <table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Configuration</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">pixel</td> <td>pixel interleaved data (default)</td> </tr> <tr> <td style="border-right-style: solid;">band</td> <td>band interleaved data.</td> </tr> </table> </dd>
</dl><dl> 
<dt><b>-p photo</b></dt> 
<dd>photometric interpretation (color space) of the input image, where <i>photo</i> may be one of: <table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Photometric</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">miniswhite</td> <td>white color represented with 0 value</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">minisblack</td> <td>black color represented with 0 value (default)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">rgb</td> <td>image has RGB color model</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">cmyk</td> <td>image has CMYK (separated) color model</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">ycbcr</td> <td>image has YCbCr color model</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">cielab</td> <td>image has CIE L*a*b color model</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">icclab</td> <td>image has ICC L*a*b color model</td> </tr> <tr> <td style="border-right-style: solid;">itulab</td> <td>image has ITU L*a*b color model</td> </tr> </table> </dd>
</dl><dl> 
<dt><b>-s</b></dt> 
<dd>swap bytes fetched from the input file.</dd>
</dl><dl> 
<dt><b>-L</b></dt> 
<dd>input data has LSB2MSB bit order (default).</dd>
</dl><dl> 
<dt><b>-M</b></dt> 
<dd>input data has MSB2LSB bit order.</dd>
</dl><dl> 
<dt><b>-c</b></dt> 
<dd>Specify a compression scheme to use when writing image data: <b>-c none</b> for no compression, <b>-c packbits</b> for the PackBits compression algorithm (the default), <b>-c jpeg</b> for the baseline JPEG compression algorithm, <b>-c zip</b> for the Deflate compression algorithm, <b>-c lzw</b> for Lempel-Ziv &amp; Welch.</dd>
</dl><h2>GUESSING THE IMAGE GEOMETRY</h2>
<p><b>raw2tif</b> can guess image width and height in case one or both of these parameters are not specified. If you omit one of those parameters, the complementary one will be calculated based on the file size (taking into account header size, number of bands and data type). If you omit both parameters, the statistical approach will be used. Utility will compute correlation coefficient between two lines at the image center using several appropriate line sizes and the highest absolute value of the coefficient will indicate the right line size. That is why you should be cautious with the very large images, because guessing process may take a while (depending on your system performance). Of course, the utility can't guess the header size, number of bands and data type, so it should be specified manually. If you don't know anything about your image, just try with the several combinations of those options.</p>
<p>There is no magic, it is just a mathematical statistics, so it can be wrong in some cases. But for most ordinary images guessing method will work fine.</p> <h2>SEE ALSO</h2>
<p>pal2rgb (1), tiffinfo (1), tiffcp (1), tiffmedian (1), libtiff (3tiff)</p> <h2>Author</h2>
<p>LibTIFF contributors</p> <h2>Copyright</h2>
<p>1988-2025, LibTIFF contributors</p>

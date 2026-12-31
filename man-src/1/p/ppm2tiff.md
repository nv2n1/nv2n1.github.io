---

title: "ppm2tiff(1)"
name: "ppm2tiff"
section: "1"
letter: "p"
url: "/docs/linux/man/1-ppm2tiff/"
description: "ppm2tiff – create a TIFF file from PPM, PGM and PBM image files"
---

<p>ppm2tiff – create a TIFF file from PPM, PGM and PBM image files</p>
<p>Synopsis</p>
<p><b>ppm2tiff</b> [ <i>options</i> ] [ <i>input.ppm</i> ] <i>output.tif</i></p> <h2>DESCRIPTION</h2>
<p><b>ppm2tiff</b> converts a file in the PPM, PGM and PBM image formats to TIFF. By default, the TIFF image is created with data samples packed (<b>PlanarConfiguration=1</b>), compressed with the Packbits algorithm (<b>Compression=32773</b>), and with each strip no more than 8 kilobytes. These characteristics can be overridden, or explicitly specified with the options described below.</p>
<p>If the PPM file contains greyscale data, then the <b>PhotometricInterpretation</b> tag is set to 1 (min-is-black), otherwise it is set to 2 (RGB).</p>
<p>If no PPM file is specified on the command line, <b>ppm2tiff</b> will read from the standard input.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-c compress</b></dt> 
<dd>Specify a compression scheme to use when writing image data: <b>-c none</b> for no compression, <b>-c packbits</b> for PackBits compression (will be used by default), <b>-c lzw</b> for Lempel-Ziv &amp; Welch compression, <b>-c jpeg</b> for baseline JPEG compression, <b>-c zip</b> for Deflate compression, <b>-c g3</b> for CCITT Group 3 (T.4) compression, and <b>-c g4</b> for CCITT Group 4 (T.6) compression.</dd>
</dl><dl> 
<dt><b>-r striprows</b></dt> 
<dd>Write data with a specified number of rows per strip; by default the number of rows/strip is selected so that each strip is approximately 8 kilobytes.</dd>
</dl><dl> 
<dt><b>-R resolution</b></dt> 
<dd>Mark the resultant image to have the specified X and Y resolution (in dots/inch).</dd>
</dl><h2>SEE ALSO</h2>
<p>tiffinfo (1), tiffcp (1), tiffmedian (1), libtiff (3tiff)</p> <h2>Author</h2>
<p>LibTIFF contributors</p> <h2>Copyright</h2>
<p>1988-2025, LibTIFF contributors</p>

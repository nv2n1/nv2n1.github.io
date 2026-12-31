---

title: "pal2rgb(1)"
name: "pal2rgb"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pal2rgb/"
description: "pal2rgb – convert a palette color TIFF image to a full color image"
---

<p>pal2rgb – convert a palette color TIFF image to a full color image</p> <h2>SYNOPSIS</h2>
<pre><code>pal2rgb [ options ] input.tif output.tif</code></pre><h2>DESCRIPTION</h2>
<p><b>pal2rgb</b> converts a palette color image to a full color image by applying the colormap of the palette image to each sample to generate a full color RGB image.</p> <h2>OPTIONS</h2>
<p>Options that affect the interpretation of input data are:</p> <dl> 
<dt><b>-C numentries</b></dt> 
<dd>This option overrides the default behavior of <b>pal2rgb</b> in determining whether or not colormap entries contain 16-bit or 8-bit values. By default the colormap is inspected and if no colormap entry greater than 255 is found, the colormap is assumed to have only 8-bit values; otherwise 16-bit values (as required by the TIFF specification) are assumed. The <b>-C</b> option can be used to explicitly specify the number of bits for colormap entries: <b>-C 8</b> for 8-bit values, <b>-C 16</b> for 16-bit values.</dd>
</dl><p>Options that affect the output file format are:</p> <dl> 
<dt><b>-p planarconfig</b></dt> 
<dd>Explicitly select the planar configuration used in organizing data samples in the output image: <b>-p contig</b> for samples packed contiguously, and <b>-p separate</b> for samples stored separately. By default samples are packed.</dd>
</dl><dl> 
<dt><b>-c compress</b></dt> 
<dd>Use the specified compression algorithm to encoded image data in the output file: <b>-c packbits</b> for Macintosh Packbits, <b>-c lzw</b> for Lempel-Ziv &amp; Welch, <b>-c zip</b> for Deflate, <b>-c none</b> for no compression. If no compression-related option is specified, the input file's compression algorithm is used.</dd>
</dl><dl> 
<dt><b>-r striprows</b></dt> 
<dd>Explicitly specify the number of rows in each strip of the output file. If the <b>-r</b> option is not specified, a number is selected such that each output strip has approximately 8 kilobytes of data in it.</dd>
</dl><h2>BUGS</h2>
<p>Only 8-bit images are handled.</p> <h2>SEE ALSO</h2>
<p>tiffinfo (1), tiffcp (1), tiffmedian (1), libtiff (3tiff)</p> <h2>Author</h2>
<p>LibTIFF contributors</p> <h2>Copyright</h2>
<p>1988-2025, LibTIFF contributors</p>

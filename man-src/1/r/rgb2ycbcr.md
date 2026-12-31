---

title: "rgb2ycbcr(1)"
name: "rgb2ycbcr"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rgb2ycbcr/"
description: "rgb2ycbcr – convert non-YCbCr TIFF images to a YCbCr TIFF image"
---

<p>rgb2ycbcr – convert non-YCbCr TIFF images to a YCbCr TIFF image</p> <h2>SYNOPSIS</h2>
<pre><code>rgb2ycbcr [ options ] src1.tif src2.tif … dst.tif</code></pre><h2>DESCRIPTION</h2>
<p><b>rgb2ycbcr</b> converts RGB color, greyscale, or bi-level TIFF images to YCbCr images by transforming and sampling pixel data. If multiple files are specified on the command line each source file is converted to a separate directory in the destination file.</p>
<p>By default, chrominance samples are created by sampling 2 by 2 blocks of luminance values; this can be changed with the <b>-h</b> and <b>-v</b> options. Output data are compressed with the <b>PackBits</b> compression scheme, by default; an alternate scheme can be selected with the <b>-c</b> option. By default, output data are compressed in strips with the number of rows in each strip selected so that the size of a strip is never more than 8 kilobytes; the <b>-r</b> option can be used to explicitly set the number of rows per strip.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-c compress</b></dt> 
<dd>Specify a compression scheme to use when writing image data: <b>-c none</b> for no compression, <b>-c packbits</b> for the PackBits compression algorithm (the default), <b>-c jpeg</b> for the JPEG compression algorithm, <b>-c zip</b> for the deflate compression algorithm, and <b>-c lzw</b> for Lempel-Ziv &amp; Welch.</dd>
</dl><dl> 
<dt><b>-h size</b></dt> 
<dd>Set the horizontal sampling dimension to one of: 1, 2 (default), or 4.</dd>
</dl><dl> 
<dt><b>-r striprows</b></dt> 
<dd>Write data with a specified number of rows per strip; by default the number of rows/strip is selected so that each strip is approximately 8 kilobytes.</dd>
</dl><dl> 
<dt><b>-v size</b></dt> 
<dd>Set the vertical sampling dimension to one of: 1, 2 (default), or 4.</dd>
</dl><h2>SEE ALSO</h2>
<p>tiffinfo (1), tiffcp (1), libtiff (3tiff)</p> <h2>Author</h2>
<p>LibTIFF contributors</p> <h2>Copyright</h2>
<p>1988-2025, LibTIFF contributors</p>

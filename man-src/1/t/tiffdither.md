---

title: "tiffdither(1)"
name: "tiffdither"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tiffdither/"
description: "tiffdither – convert a greyscale TIFF image to bilevel using dithering"
---

<p>tiffdither – convert a greyscale TIFF image to bilevel using dithering</p> <h2>SYNOPSIS</h2>
<pre><code>tiffdither [ options ] input.tif output.tif</code></pre><h2>DESCRIPTION</h2>
<p><b>tiffdither</b> converts a single channel 8-bit greyscale image to a bilevel image using Floyd-Steinberg error propagation with thresholding.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-c compress</b></dt> 
<dd>Specify the compression to use for data written to the output file: <table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Compression</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">none</td> <td>no compression</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">packbits</td> <td>PackBits compression</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">lzw</td> <td>Lempel-Ziv &amp; Welch compression</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">zip</td> <td>Deflate compression</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">g3</td> <td>CCITT Group 3 (T.4) compression</td> </tr> <tr> <td style="border-right-style: solid;">g4</td> <td>for CCITT Group 4 (T.6) compression</td> </tr> </table> <p>By default <b>tiffdither</b> will compress data according to the value of the <b>Compression</b> tag found in the source file.</p> <p>The CCITT Group 3 and Group 4 compression algorithms can only be used with bilevel data.</p> <p>Group 3 compression can be specified together with several T.4-specific options: <b>1d</b> for 1-dimensional encoding, <b>2d</b> for 2-dimensional encoding, and <b>fill</b> to force each encoded scanline to be zero-filled so that the terminating EOL code lies on a byte boundary. Group 3-specific options are specified by appending a <b>:</b>-separated list to the <b>g3</b> option; e.g. <b>-c g3:2d:fill</b> to get 2D-encoded data with byte-aligned EOL codes.</p> <p>LZW compression can be specified together with a <b>predictor</b> value. A predictor value of 2 causes each scanline of the output image to undergo horizontal differencing before it is encoded; a value of 1 forces each scanline to be encoded without differencing. LZW-specific options are specified by appending a <b>:</b>-separated list to the <b>lzw</b> option; e.g. <b>-c lzw:2</b> for LZW compression with horizontal differencing.</p> </dd>
</dl><dl> 
<dt><b>-f</b></dt> 
<dd>Specify the bit fill order to use in writing output data. By default, <b>tiffdither</b> will create a new file with the same fill order as the original. Specifying <b>-f lsb2msb</b> will force data to be written with the <b>FillOrder</b> tag set to <b>LSB2MSB</b>, while <b>-f msb2lsb</b> will force data to be written with the <b>FillOrder</b> tag set to <b>MSB2LSB</b>.</dd>
</dl><dl> 
<dt><b>-r</b></dt> 
<dd>Make each strip have no more than the given number of rows.</dd>
</dl><dl> 
<dt><b>-t</b></dt> 
<dd>Set the threshold value for dithering. By default the threshold value is 128.</dd>
</dl><h2>NOTES</h2>
<p>The dither algorithm is taken from the <b>tiffmedian</b> program (written by Paul Heckbert).</p> <h2>SEE ALSO</h2>
<p>pal2rgb (1), fax2tiff (1), tiffinfo (1), tiffcp (1), tiff2bw (3tiff)</p> <h2>Author</h2>
<p>LibTIFF contributors</p> <h2>Copyright</h2>
<p>1988-2025, LibTIFF contributors</p>

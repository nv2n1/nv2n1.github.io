---

title: "fax2tiff(1)"
name: "fax2tiff"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fax2tiff/"
description: "fax2tiff – create a TIFF Class F fax file from raw fax data"
---

<p>fax2tiff – create a TIFF Class F fax file from raw fax data</p> <h2>SYNOPSIS</h2>
<pre><code>fax2tiff [ options ] [ -o output.tif ] input.raw</code></pre><h2>DESCRIPTION</h2>
<p><b>fax2tiff</b> creates a TIFF file containing CCITT Group 3 or Group 4 encoded data from one or more files containing &quot;raw&quot; Group 3 or Group 4 encoded data (typically obtained directly from a fax modem). By default, each row of data in the resultant TIFF file is 1-dimensionally encoded and padded or truncated to 1728 pixels, as needed. The resultant image is a set of low resolution (98 lines/inch) or medium resolution (196 lines/inch) pages, each of which is a single strip of data. The generated file conforms to the TIFF Class F (FAX) specification for storing facsimile data. This means, in particular, that each page of the data does <b>not</b> include the trailing <i>&quot;return to control&quot;</i> (<b>RTC</b>) code; as required for transmission by the CCITT Group 3 specifications. The old, &quot;classic&quot;, format is created if the <b>-c</b> option is used. (The Class F format can also be requested with the <b>-f</b> option.)</p>
<p>The default name of the output image is <b>fax.tif</b>; this can be changed with the <b>-o</b> option. Each input file is assumed to be a separate page of facsimile data from the same document. The order in which input files are specified on the command line is the order in which the resultant pages appear in the output file.</p> <h2>OPTIONS</h2>
<p>Options that affect the interpretation of input data are:</p> <dl> 
<dt><b>-3</b></dt> 
<dd>Assume input data is CCITT Group 3 encoded (default).</dd>
</dl><dl> 
<dt><b>-4</b></dt> 
<dd>Assume input data is CCITT Group 4 encoded.</dd>
</dl><dl> 
<dt><b>-U</b></dt> 
<dd>Assume input data is uncompressed (Group 3 or Group 4).</dd>
</dl><dl> 
<dt><b>-1</b></dt> 
<dd>Assume input data is encoded with the 1-dimensional version of the CCITT Group 3 Huffman encoding algorithm (default).</dd>
</dl><dl> 
<dt><b>-2</b></dt> 
<dd>Assume input data is 2-dimensional version of the CCITT Group 3 Huffman encoding algorithm.</dd>
</dl><dl> 
<dt><b>-P</b></dt> 
<dd>Assume input data is <b>not</b> EOL-aligned (default). This option has effect with Group 3 encoded input only.</dd>
</dl><dl> 
<dt><b>-A</b></dt> 
<dd>Assume input data is EOL-aligned. This option has effect with Group 3 encoded input only.</dd>
</dl><dl> 
<dt><b>-M</b></dt> 
<dd>Treat input data as having bits filled from most significant bit (<b>MSB</b>) to most least bit (<b>LSB</b>).</dd>
</dl><dl> 
<dt><b>-L</b></dt> 
<dd>Treat input data as having bits filled from least significant bit (<b>LSB</b>) to most significant bit (<b>MSB</b>) (default).</dd>
</dl><dl> 
<dt><b>-B</b></dt> 
<dd>Assume input data was encoded with black as 0 and white as 1.</dd>
</dl><dl> 
<dt><b>-W</b></dt> 
<dd>Assume input data was encoded with black as 1 and white as 0 (default).</dd>
</dl><dl> 
<dt><b>-R</b></dt> 
<dd>Specify the vertical resolution, in lines/inch, of the input images. By default input are assumed to have a vertical resolution of 196 lines/inch. If images are low resolution facsimile, a value of 98 lines/inch should be specified.</dd>
</dl><dl> 
<dt><b>-X</b></dt> 
<dd>Specify the width, in pixels, of the input images. By default input are assumed to have a width of 1728 pixels.</dd>
</dl><p>Options that affect the output file format are:</p> <dl> 
<dt><b>-o</b></dt> 
<dd>Specify the name of the output file.</dd>
</dl><dl> 
<dt><b>-7</b></dt> 
<dd>Force output to be compressed with the CCITT Group 3 Huffman encoding algorithm (default).</dd>
</dl><dl> 
<dt><b>-8</b></dt> 
<dd>Force output to be compressed with the CCITT Group 4 Huffman encoding.</dd>
</dl><dl> 
<dt><b>-u</b></dt> 
<dd>Force output to be uncompressed (Group 3 or Group 4).</dd>
</dl><dl> 
<dt><b>-5</b></dt> 
<dd>Force output to be encoded with the 1-dimensional version of the CCITT Group 3 Huffman encoding algorithm.</dd>
</dl><dl> 
<dt><b>-6</b></dt> 
<dd>Force output to be encoded with the 2-dimensional version of the CCITT Group 3 Huffman encoding algorithm (default).</dd>
</dl><dl> 
<dt><b>-a</b></dt> 
<dd>Force the last bit of each <i>&quot;End Of Line&quot;</i> (<b>EOL</b>) code to land on a byte boundary (default). This &quot;zero padding&quot; will be reflected in the contents of the <b>Group3Options</b> tag of the resultant TIFF file. This option has effect with Group 3 encoded output only.</dd>
</dl><dl> 
<dt><b>-p</b></dt> 
<dd>Do not EOL-align output. This option has effect with Group 3 encoded output only.</dd>
</dl><dl> 
<dt><b>-c</b></dt> 
<dd>Generate &quot;classic&quot; Group 3 TIFF format.</dd>
</dl><dl> 
<dt><b>-f</b></dt> 
<dd>Generate TIFF Class F (TIFF/F) format (default).</dd>
</dl><dl> 
<dt><b>-m</b></dt> 
<dd>Force output data to have bits filled from most significant bit (<b>MSB</b>) to most least bit (<b>LSB</b>).</dd>
</dl><dl> 
<dt><b>-l</b></dt> 
<dd>Force output data to have bits filled from least significant bit (<b>LSB</b>) to most significant bit (<b>MSB</b>) (default).</dd>
</dl><dl> 
<dt><b>-r</b></dt> 
<dd>Specify the number of rows (scanlines) in each strip of data written to the output file. By default (or when value <b>0</b> is specified), <b>tiffcp</b> attempts to set the rows/strip that no more than 8 kilobytes of data appear in a strip (with except of G3/G4 compression schemes). If you specify special value <b>-1</b> it will results in infinite number of the rows per strip. The entire image will be the one strip in that case. This is default in case of G3/G4 output compression schemes.</dd>
</dl><dl> 
<dt><b>-s</b></dt> 
<dd>Stretch the input image vertically by writing each input row of data twice to the output file.</dd>
</dl><dl> 
<dt><b>-v</b></dt> 
<dd>Force <b>fax2tiff</b> to print the number of rows of data it retrieved from the input file.</dd>
</dl><dl> 
<dt><b>-z</b></dt> 
<dd>Force output to be compressed with the LZW encoding.</dd>
</dl><h2>DIAGNOSTICS</h2>
<p>The following warnings and errors come from the decoding routines in the library.</p>
<p><b>&quot;Warning, %s: Premature EOL at scanline %d (x %d).en&quot;</b>:</p> <p>The input data had a row that was shorter than the expected width. The row is padded with white.</p><p><b>&quot;%s: Premature EOF at scanline %d (x %d).en&quot;</b>:</p> <p>The decoder ran out of data in the middle of a scanline. The resultant row is padded with white.</p><p><b>&quot;%s: Bad code word at row %d, x %den&quot;</b>:</p> <p>An invalid Group 3 <b>code</b> was encountered while decoding the input file. The row number and horizontal position is given. The remainder of the input row is discarded, while the corresponding output row is padded with white.</p><p><b>&quot;%s: Bad 2D code word at scanline %d.en&quot;</b>:</p> <p>An invalid Group 4 or 2D Group 3 <b>code</b> was encountered while decoding the input file. The row number and horizontal position is given. The remainder of the input row is discarded, while the corresponding output row is padded with white.</p><h2>BUGS</h2>
<p>Input data are assumed to have a a &quot;top left&quot; orientation; it should be possible to override this assumption from the command line.</p> <h2>SEE ALSO</h2>
<p>&quot;CCITT Recommendation T.4&quot; (Standardization of Group 3 Facsimile Apparatus for Document Transmission).</p>
<p>&quot;The Spirit of TIFF Class F&quot;, an appendix to the TIFF 5.0 specification prepared by Cygnet Technologies.</p>
<p>tiffinfo (1), tiffdither (1), tiffgt (1), libtiff (3tiff)</p> <h2>Author</h2>
<p>LibTIFF contributors</p> <h2>Copyright</h2>
<p>1988-2025, LibTIFF contributors</p>

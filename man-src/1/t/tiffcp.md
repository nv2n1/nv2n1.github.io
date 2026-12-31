---

title: "tiffcp(1)"
name: "tiffcp"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tiffcp/"
description: "tiffcp – copy (and possibly convert) a TIFF file"
---

<p>tiffcp – copy (and possibly convert) a TIFF file</p> <h2>SYNOPSIS</h2>
<pre><code>tiffcp [ options ] src1.tif … srcN.tif dst.tif</code></pre><h2>DESCRIPTION</h2>
<p><b>tiffcp</b> combines one or more files created according to the Tag Image File Format, Revision 6.0 into a single TIFF file. Because the output file may be compressed using a different algorithm than the input files, <b>tiffcp</b> is most often used to convert between different compression schemes.</p>
<p>By default, <b>tiffcp</b> will copy all the understood tags in a TIFF directory of an input file to the associated directory in the output file.</p>
<p><b>tiffcp</b> can be used to reorganize the storage characteristics of data in a file, but it is explicitly intended to not alter or convert the image data content in any way.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-a</b></dt> 
<dd>Append to an existing output file instead of overwriting it.</dd>
</dl><dl> 
<dt><b>-b image</b></dt> 
<dd>subtract the following monochrome image from all others processed. This can be used to remove a noise bias from a set of images. This bias image is typically an image of noise the camera saw with its shutter closed.</dd>
</dl><dl> 
<dt><b>-B</b></dt> 
<dd>Force output to be written with Big-Endian byte order. This option only has an effect when the output file is created or overwritten and not when it is appended to.</dd>
</dl><dl> 
<dt><b>-C</b></dt> 
<dd>Suppress the use of &quot;strip chopping&quot; when reading images that have a single strip/tile of uncompressed data.</dd>
</dl><dl> 
<dt><b>-c</b></dt> 
<dd>Specify the compression to use for data written to the output file: <b>-c none</b> for no compression, <b>-c packbits</b> for PackBits compression, <b>-c lzw</b> for Lempel-Ziv &amp; Welch compression, <b>-c zip</b> for Deflate compression, <b>-c lzma</b> for LZMA2 compression, <b>-c jpeg</b> for baseline JPEG compression, <b>-c g3</b> for CCITT Group 3 (T.4) compression, <b>-c g4</b> for CCITT Group 4 (T.6) compression, or <b>-c sgilog</b> for SGILOG compression. <p>By default <b>tiffcp</b> will compress data according to the value of the <b>Compression</b> tag found in the source file.</p> <p>The CCITT Group 3 and Group 4 compression algorithms can only be used with bilevel data.</p> <p>Group 3 compression can be specified together with several T.4-specific options:</p> </dd>
</dl> <ul> <li><b>1d</b> for 1-dimensional encoding,</li> <li><b>2d</b> for 2-dimensional encoding, and</li> <li><b>fill</b> to force each encoded scanline to be zero-filled so that the terminating EOL code lies on a byte boundary.</li>
</ul>
<p>Group 3-specific options are specified by appending a <b>:</b>-separated list to the <b>g3</b> option; e.g. <b>-c g3:2d:fill</b> to get 2D-encoded data with byte-aligned EOL codes.</p>
<p>LZW, Deflate and LZMA2 compression can be specified together with a <b>predictor</b> value. A predictor value of 2 causes each scanline of the output image to undergo horizontal differencing before it is encoded; a value of 1 forces each scanline to be encoded without differencing. A value 3 is for floating point predictor which you can use if the encoded data are in floating point format. LZW-specific options are specified by appending a <b>:</b>-separated list to the <b>lzw</b> option; e.g. <b>-c lzw:2</b> for LZW compression with horizontal differencing.</p>
<p>Deflate and LZMA2 encoders support various compression levels (or encoder presets) set as character <b>p</b> and a preset number. <b>p1</b> is the fastest one with the worst compression ratio and <b>p9</b> is the slowest but with the best possible ratio; e.g. <b>-c zip:3:p9</b> for Deflate encoding with maximum compression level and floating point predictor.</p>
<p>For the Deflate codec, and in a libtiff build with libdeflate enabled, <b>p12</b> is actually the maximum level.</p>
<p>For the Deflate codec, and in a libtiff build with libdeflate enabled, <b>s0</b> can be used to require zlib to be used, and <b>s1</b> for libdeflate (defaults to libdeflate when it is available).</p><dl> 
<dt><b>-f fillorder</b></dt> 
<dd>Specify the bit fill order to use in writing output data. By default, <b>tiffcp</b> will create a new file with the same fill order as the original. Specifying <b>-f lsb2msb</b> will force data to be written with the <b>FillOrder</b> tag set to <b>LSB2MSB</b>, while <b>-f msb2lsb</b> will force data to be written with the <b>FillOrder</b> tag set to <b>MSB2LSB</b>.</dd>
</dl><dl> 
<dt><b>-i</b></dt> 
<dd>Ignore non-fatal read errors and continue processing of the input file.</dd>
</dl><dl> 
<dt><b>-l</b></dt> 
<dd>Specify the length of a tile (in pixels). <p><b>tiffcp</b> attempts to set the tile dimensions so that no more than 8 kilobytes of data appear in a tile.</p> </dd>
</dl><dl> 
<dt><b>-L</b></dt> 
<dd>Force output to be written with Little-Endian byte order. This option only has an effect when the output file is created or overwritten and not when it is appended to.</dd>
</dl><dl> 
<dt><b>-M</b></dt> 
<dd>Suppress the use of memory-mapped files when reading images.</dd>
</dl><dl> 
<dt><b>-o offset</b></dt> 
<dd>Set initial directory offset.</dd>
</dl><dl> 
<dt><b>-p</b></dt> 
<dd>Specify the planar configuration to use in writing image data that has one 8-bit sample per pixel. By default, <b>tiffcp</b> will create a new file with the same planar configuration as the original. Specifying <b>-p contig</b> will force data to be written with multi-sample data packed together, while <b>-p separate</b> will force samples to be written in separate planes.</dd>
</dl><dl> 
<dt><b>-r</b></dt> 
<dd>Specify the number of rows (scanlines) in each strip of data written to the output file. By default (or when value <b>0</b> is specified), <b>tiffcp</b> attempts to set the rows/strip that no more than 8 kilobytes of data appear in a strip. If you specify special value <b>-1</b> it will results in infinite number of the rows per strip. The entire image will be the one strip in that case.</dd>
</dl><dl> 
<dt><b>-s</b></dt> 
<dd>Force the output file to be written with data organized in strips (rather than tiles).</dd>
</dl><dl> 
<dt><b>-t</b></dt> 
<dd>Force the output file to be written with data organized in tiles (rather than strips). options can be used to force the resultant image to be written as strips or tiles of data, respectively.</dd>
</dl><dl> 
<dt><b>-w</b></dt> 
<dd>Specify the width of a tile (in pixels). :program::<i>tiffcp</i> attempts to set the tile dimensions so that no more than 8 kilobytes of data appear in a tile.</dd>
</dl><dl> 
<dt><b>-x</b></dt> 
<dd>Force the output file to be written with <b>PAGENUMBER</b> value in sequence.</dd>
</dl><dl> 
<dt><b>-8</b></dt> 
<dd>Write BigTIFF instead of classic TIFF format.</dd>
</dl><dl> 
<dt><b>-,= character</b></dt> 
<dd>substitute <i>character</i> for <b>,</b> in parsing image directory indices in files. This is necessary if filenames contain commas. Note that <b>-,=</b> with whitespace immediately following will disable the special meaning of the <b>,</b> entirely. See examples.</dd>
</dl><dl> 
<dt><b>-m size</b></dt> 
<dd>Set maximum memory allocation size (in MiB). The default is 256MiB. Set to 0 to disable the limit.</dd>
</dl><h2>EXAMPLES</h2>
<p>The following concatenates two files and writes the result using LZW encoding:</p> 
<pre>tiffcp -c lzw a.tif b.tif result.tif
</pre>
<p>To convert a G3 1d-encoded TIFF to a single strip of G4-encoded data the following might be used:</p> 
<pre>tiffcp -c g4 -r 10000 g3.tif g4.tif
</pre>
<p>(1000 is just a number that is larger than the number of rows in the source file.)</p>
<p>To extract a selected set of images from a multi-image TIFF file, the file name may be immediately followed by a <b>,</b> separated list of image directory indices. The first image is always in directory 0. Thus, to copy the 1st and 3rd images of image file <b>album.tif</b> to <b>result.tif</b>:</p> 
<pre>tiffcp album.tif,0,2 result.tif
</pre>
<p>A trailing comma denotes remaining images in sequence. The following command will copy all image with except the first one:</p> 
<pre>tiffcp album.tif,1, result.tif
</pre>
<p>Given file <b>CCD.tif</b> whose first image is a noise bias followed by images which include that bias, subtract the noise from all those images following it (while decompressing) with the command:</p> 
<pre>tiffcp -c none -b CCD.tif CCD.tif,1, result.tif
</pre>
<p>If the file above were named <b>CCD,X.tif</b>, the <b>-,=</b> option would be required to correctly parse this filename with image numbers, as follows:</p> 
<pre>tiffcp -c none -,=% -b CCD,X.tif CCD,X%1%.tif result.tif
</pre>
<h2>SEE ALSO</h2>
<p>pal2rgb (1), tiffinfo (1), tiffcmp (1), tiffmedian (1), tiffsplit (1), libtiff (3tiff)</p> <h2>Author</h2>
<p>LibTIFF contributors</p> <h2>Copyright</h2>
<p>1988-2025, LibTIFF contributors</p>

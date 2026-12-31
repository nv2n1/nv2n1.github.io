---

title: "tiffcmp(1)"
name: "tiffcmp"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tiffcmp/"
description: "tiffcmp – compare two TIFF files"
---

<p>tiffcmp – compare two TIFF files</p> <h2>SYNOPSIS</h2>
<pre><code>tiffcmp [ options ] file1.tif file2.tif</code></pre><h2>DESCRIPTION</h2>
<p><b>tiffcmp</b> compares the tags and data in two files created according to the Tagged Image File Format, Revision 6.0. The schemes used for compressing data in each file are immaterial when data are compared-data are compared on a scanline-by-scanline basis after decompression. Most directory tags are checked; notable exceptions are: <b>GrayResponseCurve</b>, <b>ColorResponseCurve</b>, and <b>ColorMap</b> tags. Data will not be compared if any of the <b>BitsPerSample</b>, <b>SamplesPerPixel</b>, or <b>ImageWidth</b> values are not equal. By default, <b>tiffcmp</b> will terminate if it encounters any difference.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-l</b></dt> 
<dd>List each byte of image data that differs between the files.</dd>
</dl><dl> 
<dt><b>-z number</b></dt> 
<dd>List specified number of image data bytes that differs between the files.</dd>
</dl><dl> 
<dt><b>-t</b></dt> 
<dd>Ignore any differences in directory tags.</dd>
</dl><h2>BUGS</h2>
<p>Tags that are not recognized by the library are not compared; they may also generate spurious diagnostics.</p>
<p>The image data of tiled files is not compared, since the <b>TIFFReadScanline()</b> function is used. An error will be reported for tiled files.</p>
<p>The pixel and/or sample number reported in differences may be off in some exotic cases.</p> <h2>SEE ALSO</h2>
<p>pal2rgb (1), tiffinfo (1), tiffcp (1), tiffmedian (1), libtiff (3tiff)</p> <h2>Author</h2>
<p>LibTIFF contributors</p> <h2>Copyright</h2>
<p>1988-2025, LibTIFF contributors</p>

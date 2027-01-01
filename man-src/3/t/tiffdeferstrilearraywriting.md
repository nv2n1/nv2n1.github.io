---
title: "TIFFDeferStrileArrayWriting(3)"
name: "tiffdeferstrilearraywriting"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tiffdeferstrilearraywriting/"
description: "TIFFDeferStrileArrayWriting – defer strile array writing"
---

<p>TIFFDeferStrileArrayWriting – defer strile array writing</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tiffio.h&gt;</code></pre><dl> 
<dt><b>int TIFFDeferStrileArrayWriting(TIFF *tif)</b></dt> 

</dl><dl> 
<dt><b>int TIFFForceStrileArrayWriting(TIFF *tif)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>TIFFDeferStrileArrayWriting()</b> is an advanced writing function that must be used in a particular sequence, and generally together with <b>TIFFForceStrileArrayWriting()</b>, to achieve its intended effect. Their aim is to control when and where the <b>StripOffsets</b> / <b>StripByteCounts</b> or <b>TileOffsets</b> / <b>TileByteCounts</b> arrays are written into the file.</p>
<p>The purpose of this is to generate 'cloud-optimized geotiff' files where the first KB of the file only contain the IFD entries without the potentially large strile arrays. Those are written afterwards.</p>
<p>More precisely, when <b>TIFFWriteCheck()</b> is called, the tag entries for those arrays will be written with type = count = offset = 0 as a temporary value.</p>
<p>Its effect is only valid for the current directory, and before <b>TIFFWriteDirectory()</b> is first called, and will be reset when changing directory.</p>
<p>The typical sequence of calls is:</p> 
<pre>TIFFOpen()
/* or TIFFCreateDirectory(tif) */
/* Set fields with calls to TIFFSetField(tif, ...) */
TIFFDeferStrileArrayWriting(tif)
TIFFWriteCheck(tif, ...)
TIFFWriteDirectory(tif)
/* ... potentially create other directories and come back to the above directory */
TIFFForceStrileArrayWriting(tif) /* emit the arrays at the end of file */
</pre>
<h2>RETURNS</h2>
<p>1 in case of success, 0 otherwise.</p> <h2>DIAGNOSTICS</h2>
<p>All error messages are directed to the <b>TIFFErrorExtR()</b> routine. Likewise, warning messages are directed to the <b>TIFFWarningExtR()</b> routine.</p> <h2>NOTE</h2>
<p>This functionality was introduced with libtiff 4.1.</p> <h2>SEE ALSO</h2>
<p>libtiff (3tiff)</p> <h2>Author</h2>
<p>LibTIFF contributors</p> <h2>Copyright</h2>
<p>1988-2025, LibTIFF contributors</p>

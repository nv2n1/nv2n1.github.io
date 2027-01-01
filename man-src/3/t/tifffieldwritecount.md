---
title: "TIFFFieldWriteCount(3)"
name: "tifffieldwritecount"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tifffieldwritecount/"
description: "TIFFFieldWriteCount – get number of values to be written to field"
---

<p>TIFFFieldWriteCount – get number of values to be written to field</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tiffio.h&gt;</code></pre><dl> 
<dt><b>int TIFFFieldWriteCount(const TIFFField *fip)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>TIFFFieldWriteCount()</b> returns the number of values to be written into the specified TIFF field; that is, the number of arguments that should be supplied to <b>TIFFSetField()</b>. For most field types this is a small positive integer, typically 1 or 2, but there are some special values:</p> <ul> <li><b>TIFF_VARIABLE</b> indicates that a variable number of values is possible; then, a <b>uint16_t</b> <i>count</i> argument and a pointer <i>data</i> argument must be supplied to <b>TIFFSetField()</b>.</li> <li><b>TIFF_VARIABLE2</b> is the same as <b>TIFF_VARIABLE</b> except that the <i>count</i> argument must have type uint32_t. (On most modern machines, this makes no practical difference, and the <i>count</i> argument can simply be an int in either case.)</li> <li><b>TIFF_SPP</b> indicates that the number of arguments must be equal to the image's number of samples per pixel.</li>
</ul><p><i>fip</i> is a field information pointer previously returned by <b>TIFFFindField()</b>, <b>TIFFFieldWithTag()</b>, or <b>TIFFFieldWithName()</b>.</p>
<p>For most field types, <b>TIFFFieldWriteCount()</b> returns the same value as <b>TIFFFieldReadCount()</b>, but there are some exceptions.</p> <h2>RETURN VALUES</h2>
<p><b>TIFFFieldWriteCount()</b> returns an integer.</p> <h2>SEE ALSO</h2>
<p>TIFFFieldDataType (3tiff), TIFFFieldName (3tiff), TIFFFieldPassCount (3tiff), TIFFFieldQuery (3tiff), TIFFFieldReadCount (3tiff), TIFFFieldTag (3tiff), libtiff (3tiff)</p> <h2>Author</h2>
<p>LibTIFF contributors</p> <h2>Copyright</h2>
<p>1988-2025, LibTIFF contributors</p>

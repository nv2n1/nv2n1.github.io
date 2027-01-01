---
title: "TIFFFieldReadCount(3)"
name: "tifffieldreadcount"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tifffieldreadcount/"
description: "TIFFFieldReadCount – get number of values to be read from field"
---

<p>TIFFFieldReadCount – get number of values to be read from field</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tiffio.h&gt;</code></pre><dl> 
<dt><b>int TIFFFieldReadCount(const TIFFField *fip)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>TIFFFieldReadCount()</b> returns the number of values available to be read from the specified TIFF field; that is, the number of arguments that should be supplied to <b>TIFFGetField()</b>. For most field types this is a small positive integer, typically 1 or 2, but there are some special values:</p> <ul> <li><b>TIFF_VARIABLE</b> <b>= -1</b> indicates that a variable number of values is possible; then, a <b>uint16_t</b> <i>count</i> argument and a pointer <i>data</i> argument must be supplied to <b>TIFFGetField()</b>.</li> <li><b>TIFF_VARIABLE2</b> <b>= -3</b> is the same as <b>TIFF_VARIABLE</b> except that the <i>count</i> argument must have type <b>uint32_t</b>.</li> <li><b>TIFF_SPP</b> <b>= -2</b> indicates that the number of arguments is equal to the image's number of samples per pixel.</li>
</ul><p><i>fip</i> is a field information pointer previously returned by <b>TIFFFindField()</b>, <b>TIFFFieldWithTag()</b>, or <b>TIFFFieldWithName()</b>.</p> <h2>RETURN VALUES</h2>
<p><b>TIFFFieldReadCount()</b> returns an integer.</p> <h2>SEE ALSO</h2>
<p>TIFFFieldDataType (3tiff), TIFFFieldName (3tiff), TIFFFieldPassCount (3tiff), TIFFFieldQuery (3tiff), TIFFFieldTag (3tiff), TIFFFieldWriteCount (3tiff), libtiff (3tiff)</p> <h2>Author</h2>
<p>LibTIFF contributors</p> <h2>Copyright</h2>
<p>1988-2025, LibTIFF contributors</p>

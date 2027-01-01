---
title: "TIFFFieldDataType(3)"
name: "tifffielddatatype"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tifffielddatatype/"
description: "TIFFFieldDataType – get TIFF data type from field information"
---

<p>TIFFFieldDataType – get TIFF data type from field information</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tiffio.h&gt;</code></pre><dl> 
<dt><b>TIFFDataType TIFFFieldDataType(const TIFFField *fip)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>TIFFFieldDataType()</b> returns the data type stored in a TIFF field. <i>fip</i> is a field information pointer previously returned by <b>TIFFFindField()</b>, <b>TIFFFieldWithTag()</b>, or <b>TIFFFieldWithName()</b>.</p> <h2>RETURN VALUES</h2>
<p><b>TIFFFieldDataType()</b> returns a member of the enum type <b>TIFFDataType</b>.</p> <h2>SEE ALSO</h2>
<p>TIFFFieldName (3tiff), TIFFFieldPassCount (3tiff), TIFFFieldQuery (3tiff), TIFFFieldReadCount (3tiff), TIFFFieldTag (3tiff), TIFFFieldWriteCount (3tiff), libtiff (3tiff)</p> <h2>Author</h2>
<p>LibTIFF contributors</p> <h2>Copyright</h2>
<p>1988-2025, LibTIFF contributors</p>

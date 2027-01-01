---
title: "TIFFFieldTag(3)"
name: "tifffieldtag"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tifffieldtag/"
description: "TIFFFieldTag – get TIFF field tag value from field information"
---

<p>TIFFFieldTag – get TIFF field tag value from field information</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tiffio.h&gt;</code></pre><dl> 
<dt><b>uint32_t TIFFFieldTag(const TIFFField *fip)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>TIFFFieldTag()</b> returns the numeric tag value for a TIFF field. This can be compared to various constants exported by the <b>libtiff</b> header files, such as <b>TIFFTAG_IMAGEWIDTH</b>.</p>
<p><i>fip</i> is a field information pointer previously returned by <b>TIFFFindField()</b>, <b>TIFFFieldWithTag()</b>, or <b>TIFFFieldWithName()</b>.</p> <h2>RETURN VALUES</h2>
<p><b>TIFFFieldTag()</b> returns an integer tag value.</p> <h2>SEE ALSO</h2>
<p>TIFFFieldDataType (3tiff), TIFFFieldName (3tiff), TIFFFieldPassCount (3tiff), TIFFFieldQuery (3tiff), TIFFFieldReadCount (3tiff), TIFFFieldWriteCount (3tiff), libtiff (3tiff)</p> <h2>Author</h2>
<p>LibTIFF contributors</p> <h2>Copyright</h2>
<p>1988-2025, LibTIFF contributors</p>

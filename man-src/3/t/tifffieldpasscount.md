---
title: "TIFFFieldPassCount(3)"
name: "tifffieldpasscount"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tifffieldpasscount/"
description: "TIFFFieldPassCount – get whether to pass a count to TIFFGetField/TIFFSetField"
---

<p>TIFFFieldPassCount – get whether to pass a count to TIFFGetField/TIFFSetField</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tiffio.h&gt;</code></pre><dl> 
<dt><b>int TIFFFieldPassCount(const TIFFField *fip)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>TIFFFieldPassCount()</b> returns true (nonzero) if <b>TIFFGetField()</b> and <b>TIFFSetField()</b> expect a <b>count</b> value to be passed before the actual data pointer.</p>
<p><b>fip</b> is a field information pointer previously returned by <b>TIFFFindField()</b>, <b>TIFFFieldWithTag()</b>, <b>TIFFFieldWithName()</b>.</p>
<p>When a <b>count</b> is required, it will be of type <b>uint32_t</b> if <b>TIFFFieldReadCount()</b> reports <b>TIFF_VARIABLE2</b>, and of type <b>uint16_t</b> otherwise. Use <b>TIFFFieldWriteCount()</b> for <b>TIFFSetField()</b>, respectively. (This distinction is critical for use of <b>TIFFGetField()</b>, but normally not so for use of <b>TIFFSetField()</b>.)</p>
<p>An alternative function for the <b>count</b> value determination is <b>TIFFFieldSetGetCountSize()</b>.</p> <h2>RETURN VALUES</h2>
<p><b>TIFFFieldPassCount()</b> returns an integer that is always 1 (true) or 0 (false).</p> <h2>SEE ALSO</h2>
<p>TIFFFieldDataType (3tiff), TIFFFieldName (3tiff), TIFFFieldQuery (3tiff), TIFFFieldReadCount (3tiff), TIFFFieldTag (3tiff), TIFFFieldWriteCount (3tiff), libtiff</p> <h2>Author</h2>
<p>LibTIFF contributors</p> <h2>Copyright</h2>
<p>1988-2025, LibTIFF contributors</p>

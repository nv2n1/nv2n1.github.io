---
title: "TIFFFieldQuery(3)"
name: "tifffieldquery"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tifffieldquery/"
description: "TIFFFieldQuery – routines to query TIFF field information"
---

<p>TIFFFieldQuery – routines to query TIFF field information</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tiffio.h&gt;</code></pre><dl> 
<dt><b>const TIFFField *TIFFFieldWithName(TIFF *tif, const char *field_name)</b></dt> 

</dl><dl> 
<dt><b>const TIFFField *TIFFFieldWithTag(TIFF *tif, uint32_t tag)</b></dt> 

</dl><dl> 
<dt><b>const TIFFField *TIFFFindField(TIFF *tif, uint32_t tag, TIFFDataType dt)</b></dt> 

</dl><dl> 
<dt><b>int TIFFFieldIsAnonymous(const TIFFField *fip)</b></dt> 

</dl><dl> 
<dt><b>int TIFFFieldSetGetSize(const TIFFField *fip)</b></dt> 

</dl><dl> 
<dt><b>int TIFFFieldSetGetCountSize(const TIFFField *fip)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>TIFFFieldWithName()</b> and <b>TIFFFieldWithTag()</b> return a pointer to TIFF field information structure <i>fip</i> by the tag's <i>field_name</i> or its <i>tag</i> number.</p>
<p><b>TIFFFindField()</b> searches for the TIFF field information structure <i>fip</i> of a given <i>tag</i> number and a specific <i>TIFFDataType dt</i>. With dt== <b>TIFF_ANY</b> the behaviour is the same than for <i>TIFFFieldWithTag()</i>.</p>
<p>All three functions return <b>NULL</b>, when the tag is not registered within <b>libtiff</b> (see also Default Tag Auto-registration ).</p> <p>Such a <i>TIFFDataType</i> dependent search could be useful when the same tag is defined twice but with different data types, which is true for rare cases like TIFFTAG_XCLIPPATHUNITS. However, the <b>libtiff</b> does currently not support multiple definitions of the same tag.</p><p>The following routines return status information about TIFF fields.</p>
<p><b>fip</b> is a field information pointer previously returned by <i>TIFFFindField()</i>, <i>TIFFFieldWithTag()</i>, <i>TIFFFieldWithName()</i>.</p>
<p><b>TIFFFieldIsAnonymous()</b> returns true (nonzero) if the field, read from file, is unknown to <b>libtiff</b> and an anonymous field has been auto-registered. Return is zero &quot;0&quot; if field is known to <b>libtiff</b>. See Default Tag Auto-registration for more information.</p>
<p><b>TIFFFieldSetGetSize()</b> returns the data size in bytes of the field data type used for <b>libtiff</b> internal storage. This is also the data size of the parameter to be provided to <b>TIFFSetField()</b> and <b>TIFFGetField()</b>. Custom <b>TIFF_RATIONAL</b> values can be stored internally either as <b>float</b> or <b>double</b>. <b>TIFFFieldSetGetSize()</b> would then return &quot;4&quot; or &quot;8&quot;, respectively.</p>
<p><b>TIFFFieldSetGetCountSize()</b> returns size of <b>count</b> parameter of <b>TIFFSetField()</b> and <b>TIFFGetField()</b> and also if it is required: 0=none, 2= <b>uint16_t</b>, 4= <b>uint32_t</b>. See also description of <b>TIFFFieldReadCount()</b>.</p> <h2>DIAGNOSTICS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>TIFFFieldDataType (3tiff), TIFFFieldName (3tiff), TIFFFieldPassCount (3tiff), TIFFFieldReadCount (3tiff), TIFFFieldTag (3tiff), TIFFFieldWriteCount (3tiff), libtiff (3tiff)</p> <h2>Author</h2>
<p>LibTIFF contributors</p> <h2>Copyright</h2>
<p>1988-2025, LibTIFF contributors</p>

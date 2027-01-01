---
title: "gd_reference(3)"
name: "gd_reference"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_reference/"
description: "gd_reference – retrieve or set the reference field for a Dirfile"
---

<p>gd_reference – retrieve or set the reference field for a Dirfile</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
const char *gd_reference(DIRFILE *dirfile, const char *field_code);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_reference</b>() function sets or retrieves the reference field (see <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5)) associated with the dirfile specified by <i>dirfile</i>. If the <i>field_code</i> argument is non-NULL, the reference field for the dirfile will be set to the field specified. If <i>field_code</i> is NULL, the reference field is not modified. The field code should refer to a RAW field, and may not contain a representation suffix.</p>
 <h2>RETURN VALUE</h2>
<p>On success, <b>gd_reference</b>() returns the field code of the dirfile's reference field, which will be <i>field_code</i>, if <i>field_code</i> is non-NULL. If no <b>RAW</b> fields are defined in the dirfile, this function will return NULL, without raising an error. On error, NULL is returned and the dirfile error is set to a non-zero error value. Possible error values are:</p>
<dl> 
<dt><b>GD_E_ACCMODE</b></dt> 
<dd>The specified dirfile was opened read-only.</dd> 
<dt><b>GD_E_ALLOC</b></dt> 
<dd>The library was unable to allocate memory.</dd> 
<dt><b>GD_E_BAD_CODE</b></dt> 
<dd>The field specified by <i>field_code</i> was not found.</dd> 
<dt><b>GD_E_BAD_DIRFILE</b></dt> 
<dd>The supplied dirfile was invalid.</dd> 
<dt><b>GD_E_BAD_FIELD_TYPE</b></dt> 
<dd>The field specified by <i>field_code</i> was not a <b>RAW</b> field.</dd> 
<dt><b>GD_E_PROTECTED</b></dt> 
<dd>The metadata of the primary format specification fragment (the file named <i>format</i> in the root dirfile directory) was protected from change.</dd>
</dl>
<p>The dirfile error may be retrieved by calling <b>gd_error</b>(3). A descriptive error string for the last error encountered can be obtained from a call to <b>gd_error_string</b>(3).</p>
 <h2>HISTORY</h2>
<p>The <b>get_reference</b>() function appeared in GetData-0.4.2. It took only one parameter (the <b>DIRFILE</b>), and returned the current reference field.</p>
<p>The <b>dirfile_reference</b>() function appeared in GetData-0.5.0.</p>
<p>In GetData-0.7.0, the <b>dirfile_reference</b>() function was renamed to <b>gd_reference</b>() and the <b>get_reference</b>() function was removed.</p>
 <h2>SEE ALSO</h2>
<p><b>gd_error</b>(3), <b>gd_error_string</b>(3), <b>gd_metaflush</b>(3), <b>gd_open</b>(3), <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5), <a href="/docs/linux/man/5-dirfile-format/">dirfile-format</a>(5)</p>

---
title: "gd_put_string(3)"
name: "gd_put_string"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_put_string/"
description: "gd_put_string – write a STRING or SARRAY element to a Dirfile database"
---

<p>gd_put_string – write a STRING or SARRAY element to a Dirfile database</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
int gd_put_string(DIRFILE *dirfile, const char *field_code, const char *data_in);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_put_string</b>() function queries a <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5) database specified by <i>dirfile</i> and stores the character string <i>data_in</i> in the <b>STRING</b> or <b>SARRAY</b> scalar field, specified by <i>field_code</i>. If <i>field_code</i> specifies a <b>SARRAY</b> field, the supplied string is stored as the first element.</p>
<p>The <i>dirfile</i> argument must point to a valid DIRFILE object previously created by a call to <b>gd_open</b>(3).</p>
<p>Because string values are stored in the dirfile metadata, the new value of <i>field_code</i> won't be written to disk until the dirfile metadata is flushed with <b>gd_metaflush</b>(3), or until the dirfile is closed with <b>gd_close</b>(3).</p>
<p>The <b>gd_put_sarray</b>(3) function provides another way of storing <b>STRING</b> and <b>SARRAY</b> data to a Dirfile.</p>
 <h2>RETURN VALUE</h2>
<p>On success, <b>gd_put_string</b>() returns zero. On error, this a negative-valued error code. Possible error codes are:</p>
<dl> 
<dt><b>GD_E_ACCMODE</b></dt> 
<dd>The specified <i>dirfile</i> was opened read-only.</dd> 
<dt><b>GD_E_BAD_CODE</b></dt> 
<dd>The field specified by <i>field_code</i> was not found in the database.</dd> 
<dt><b>GD_E_BAD_DIRFILE</b></dt> 
<dd>An invalid <i>dirfile</i> was supplied.</dd> 
<dt><b>GD_E_BAD_FIELD_TYPE</b></dt> 
<dd>The supplied <i>field_code</i> referred to a field of type other than <b>SARRAY</b> or <b>STRING</b>.</dd> 
<dt><b>GD_E_INTERNAL_ERROR</b></dt> 
<dd>An internal error occurred in the library while trying to perform the task. This indicates a bug in the library. Please report the incident to the maintainer.</dd> 
<dt><b>GD_E_PROTECTED</b></dt> 
<dd>The fragment containing the string was protected from change.</dd>
</dl>
<p>The error code is also stored in the <b>DIRFILE</b> object and may be retrieved after this function returns by calling <b>gd_error</b>(3). A descriptive error string for the error may be obtained by calling <b>gd_error_string</b>(3).</p>
 <h2>HISTORY</h2>
<p>The <b>put_string</b>() function apepared in GetData-0.4.0. It returned a <b>size_t</b> cotnaining length of the string written, or zero on error.</p>
<p>In GetData-0.7.0, this function was renamed to <b>gd_put_strint</b>().</p>
<p>In GetData-0.10.0, this function's return value changed to zero on success, or or else a negative-valued error code.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-dirfile/">dirfile</a>(5), <b>gd_close</b>(3), <b>gd_get_string</b>(3), <b>gd_error</b>(3), <b>gd_error_string</b>(3), <b>gd_metaflush</b>(3), <b>gd_open</b>(3), <b>gd_put_sarray</b>(3).</p>

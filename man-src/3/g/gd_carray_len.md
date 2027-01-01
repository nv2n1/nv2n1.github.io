---
title: "gd_carray_len(3)"
name: "gd_carray_len"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_carray_len/"
description: "gd_array_len – returns the length of a CARRAY or SARRAY field in a Dirfile"
---

<p>gd_array_len – returns the length of a CARRAY or SARRAY field in a Dirfile</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
size_t gd_array_len(DIRFILE *dirfile, const char *field_code);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_array_len</b>() function queries a <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5) database specified by <i>dirfile</i> and calculates the length of the <b>CARRAY</b>, <b>CONST</b>, <b>STRING</b>, or <b>SARRAY</b> field called <i>field_code</i>. If <i>field_code</i> contains a valid representation suffix, it will be ignored.</p>
<p>The <i>dirfile</i> argument must point to a valid DIRFILE object previously created by a call to <b>gd_open</b>(3).</p>
 <h2>RETURN VALUE</h2>
<p>Upon successful completion, <b>gd_array_len</b>() returns a positive integer indicating the array length of the field specified. (The length of a <b>CONST</b> or a <b>STRING</b> field is always 1.) On error, it returns a negative-valued error code. Possible error codes are:</p>
<dl> 
<dt><b>GD_E_BAD_CODE</b></dt> 
<dd>The field specified by <i>field_code</i> was not found in the database.</dd> 
<dt><b>GD_E_BAD_DIRFILE</b></dt> 
<dd>The supplied dirfile was invalid.</dd> 
<dt><b>GD_E_BAD_FIELD_TYPE</b></dt> 
<dd>The field specified by <i>field_code</i> was not of one of the field types listed above.</dd>
</dl>
<p>The error code is also stored in the <b>DIRFILE</b> object and may be retrieved after this function returns by calling <b>gd_error</b>(3). A descriptive error string for the error may be obtained by calling <b>gd_error_string</b>(3).</p>
 <h2>HISTORY</h2>
<p>The <b>gd_carray_len</b>() function appeared in GetData-0.7.0. It was restricted to <b>CONST</b> and <b>CARRAY</b> entries.</p>
<p>In GetData-0.9.0, this function was renamed to <b>gd_array_len</b>, and <b>STRING</b> entries were now valid for this function.</p>
<p>Before GetData-0.10.0, this function could also fail with the error code <b>GD_E_ALLOC</b>.</p>
<p>In GetData-0.10.0, the error return from this function changed from -1 to a negative-valued error code.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-dirfile/">dirfile</a>(5), <b>gd_open</b>(3), <b>gd_error</b>(3), <b>gd_error_string</b>(3)</p>

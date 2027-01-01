---
title: "gd_get_sarray_slice(3)"
name: "gd_get_sarray_slice"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_get_sarray_slice/"
description: "gd_get_sarray, gd_get_sarray_slice – retrieve STRING or SARRAY data from a dirfile database"
---

<p>gd_get_sarray, gd_get_sarray_slice – retrieve STRING or SARRAY data from a dirfile database</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
int gd_get_sarray_slice(DIRFILE *dirfile, const char *field_code, unsigned int start, size_t len, const char **data_out);
int gd_get_sarray(DIRFILE *dirfile, const char *field_code, const char **data_out);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_get_sarray_slice</b>() function queries a <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5) database specified by <i>dirfile</i> for the <b>STRING</b> or <b>SARRAY</b> scalar <i>field_code</i>. Pointers to read-only string elements of the specified field are stored in the user-supplied <i>data_out</i> buffer, which must be large enough to hold <i>len</i> pointers. The first element of the field stored is given by <i>start</i>, and the number of elements stored is given by <i>len</i>.</p>
<p>The <b>gd_get_sarray</b>() function behaves similarly, except it returns the entire field, as if <b>gd_get_sarray_slice</b>() were called with <i>start</i> equal to zero and <i>len</i> equal to the value returned by <b>gd_array_len</b>(3).</p>
<p>The <i>dirfile</i> argument must point to a valid DIRFILE object previously created by a call to <b>gd_open</b>(3). The number of elements returned by <b>gd_get_sarray</b>() may be obtained by calling <b>gd_array_len</b>(3). Unlike <b>gd_getdata</b>(3), calling <b>gd_get_sarray_slice</b>() never results in a short read; attempting to read past the end of the field will result in an error, and no data will be returned.</p>
<p>If <i>field_code</i> refers to a <b>STRING</b> field, it is treated as if it were a <b>SARRAY</b> field with only one element. See the <b>gd_get_string</b>(3) manual page for an example of how to replace <b>gd_get_string</b>(3) calls with <b>gd_get_sarray</b>().</p>
 <h2>RETURN VALUE</h2>
<p>On success, <b>gd_get_sarray</b>() and <b>gd_get_sarray_slice</b>(), return zero. Storage for the strings returned by this function are managed by GetData and should not be deallocated by the caller. On error, these functions return a negative-valued error code. Possible error codes are:</p>
<dl> 
<dt><b>GD_E_ALLOC</b></dt> 
<dd>The library was unable to allocate memory.</dd> 
<dt><b>GD_E_BAD_CODE</b></dt> 
<dd>The field specified by <i>field_code</i> was not found in the database.</dd> 
<dt><b>GD_E_BAD_DIRFILE</b></dt> 
<dd>An invalid <i>dirfile</i> was supplied.</dd> 
<dt><b>GD_E_BAD_FIELD_TYPE</b></dt> 
<dd>The supplied <i>field_code</i> was not a <b>STRING</b> nor <b>SARRAY</b>.</dd> 
<dt><b>GD_E_BOUNDS</b></dt> 
<dd>A request for data beyond the end of the field was made.</dd> 
<dt><b>GD_E_INTERNAL_ERROR</b></dt> 
<dd>An internal error occurred in the library while trying to perform the task. This indicates a bug in the library. Please report the incident to the maintainer.</dd>
</dl>
<p>The error code is also stored in the <b>DIRFILE</b> object and may be retrieved after this function returns by calling <b>gd_error</b>(3). A descriptive error string for the error may be obtained by calling <b>gd_error_string</b>(3).</p>
 <h2>HISTORY</h2>
<p>The <b>gd_get_sarray</b>() and <b>gd_get_sarray_slice</b>() functions appeared in GetData-0.10.0.</p>
 <h2>SEE ALSO</h2>
<p><b>gd_array_len</b>(3), <b>gd_get_string</b>(3), <b>gd_error</b>(3), <b>gd_error_string</b>(3), <b>gd_open</b>(3), <b>gd_put_sarray_slice</b>(3), <b>gd_sarrays</b>(3), <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5)</p>

---
title: "gd_put_sarray_slice(3)"
name: "gd_put_sarray_slice"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_put_sarray_slice/"
description: "gd_put_sarray, gd_put_sarray_slice – write STRING or SARRAY data to a Dirfile database"
---

<p>gd_put_sarray, gd_put_sarray_slice – write STRING or SARRAY data to a Dirfile database</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
int gd_put_sarray_slice(DIRFILE *dirfile, const char *field_code, unsigned int start, size_t len, const char **data_in);
int gd_put_sarray(DIRFILE *dirfile, const char *field_code, const char **data_in);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_put_sarray_slice</b>() function writes string data to a <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5) database specified by <i>dirfile</i> into the <b>STRING</b> or <b>SARRAY</b> scalar array <i>field_code</i>. The location of the first element of the field into which data is stored is given by <i>start</i>, and the number of elements stored is given by <i>len</i>.</p>
<p>If <i>field_code</i> specifies a <b>STRING</b> field, it is treated as if it were a <b>SARRAY</b> field of length one.</p>
<p>The <b>gd_put_sarray</b>() function behaves similarly, except the whole scalar array is written, as if <b>gd_put_sarray_slice</b>() were called with <i>start</i> equal zero and <i>len</i> equal to the value returned by <b>gd_array_len</b>(3).</p>
<p>The argument <i>data_in</i> must point to an array of pointers to character strings, which are the values to store. The number of elements which will be stored by <b>gd_put_sarray</b>() may be obtained by calling <b>gd_array_len</b>(3). Unlike <b>gd_putdata</b>(3), writing data past the end of the field is not permitted. To add data to a <b>SARRAY</b>, first increase its length by calling <b>gd_alter_sarray</b>(3), or another equivalent function.</p>
<p>The <b>gd_put_string</b>(3) function provides another way of writing data to a <b>STRING</b> field.</p>
 <h2>RETURN VALUE</h2>
<p>On success, <b>gd_put_sarray</b>() and <b>gd_put_sarray_slice</b>() return zero. On error, they return a negative-valued error code. Possible error codes are:</p>
<dl> 
<dt><b>GD_E_ACCMODE</b></dt> 
<dd>The specified <i>dirfile</i> was opened read-only.</dd> 
<dt><b>GD_E_ALLOC</b></dt> 
<dd>The library was unable to allocate memory.</dd> 
<dt><b>GD_E_BAD_CODE</b></dt> 
<dd>The field specified by <i>field_code</i> was not found in the database.</dd> 
<dt><b>GD_E_BAD_DIRFILE</b></dt> 
<dd>An invalid <i>dirfile</i> was supplied.</dd> 
<dt><b>GD_E_BAD_FIELD_TYPE</b></dt> 
<dd>The supplied <i>field_code</i> was not a <b>STRING</b> nor a <b>SARRAY</b>.</dd> 
<dt><b>GD_E_BOUNDS</b></dt> 
<dd>A request for data beyond the end of the field was made.</dd> 
<dt><b>GD_E_INTERNAL_ERROR</b></dt> 
<dd>An internal error occurred in the library while trying to perform the task. This indicates a bug in the library. Please report the incident to the maintainer.</dd> 
<dt><b>GD_E_PROTECTED</b></dt> 
<dd>The fragment containing the constant was protected from change.</dd>
</dl>
<p>The error code is also stored in the <b>DIRFILE</b> object and may be retrieved after this function returns by calling <b>gd_error</b>(3). A descriptive error string for the error may be obtained by calling <b>gd_error_string</b>(3).</p>
 <h2>HISTORY</h2>
<p>The <b>gd_put_sarray</b>() and <b>gd_put_sarray_slice</b>() functions appeared in GetData-0.10.0.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-dirfile/">dirfile</a>(5), <b>gd_array_len</b>(3), <b>gd_sarrays</b>(3), <b>gd_error</b>(3), <b>gd_error_string</b>(3), <b>gd_get_sarray_slice</b>(3), <b>gd_open</b>(3), <b>gd_put_string</b>(3)</p>

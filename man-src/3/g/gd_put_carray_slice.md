---
title: "gd_put_carray_slice(3)"
name: "gd_put_carray_slice"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_put_carray_slice/"
description: "gd_put_carray, gd_put_carray_slice, gd_put_constant – write CONST or CARRAY data to a dirfile database"
---

<p>gd_put_carray, gd_put_carray_slice, gd_put_constant – write CONST or CARRAY data to a dirfile database</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
int gd_put_carray_slice(DIRFILE *dirfile, const char *field_code, unsigned int start, size_t len, gd_type_t data_type, const void *data_in);
int gd_put_carray(DIRFILE *dirfile, const char *field_code, gd_type_t data_type, const void *data_in);
int gd_put_constant(DIRFILE *dirfile, const char *field_code, gd_type_t data_type, const void *data_in);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_put_carray_slice</b>() function writes data to a <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5) database specified by <i>dirfile</i> into the <b>CARRAY</b> scalar array <i>field_code</i>. The data in the field is converted from the data type specified by <i>data_type</i>, and read from in the user-supplied buffer <i>data_in</i>. The location of the first element of the field into which data is stored is given by <i>start</i>, and the number of elements stored is given by <i>len</i>.</p>
<p>The <b>gd_put_carray</b>() function behaves similarly, except the whole scalar array is written, as if <b>gd_put_carray_slice</b>() were called with <i>start</i> equal zero and <i>len</i> equal to the value returned by <b>gd_array_len</b>(3). The <b>gd_put_constant</b>() function is equivalent to calling <b>gd_put_carray_slice</b>() with <i>start</i> equal to zero and <i>len</i> equal to one. None of these interfaces can write to field representations.</p>
<p>The argument <i>data_in</i> must point to a valid memory location containing all the data to be written. The number of elements which will be stored by <b>gd_put_carray</b>() may be obtained by calling <b>gd_array_len</b>(3). Unlike <b>gd_putdata</b>(3), writing data past the end of the field is not permitted. To add data to a <b>CARRAY</b>, first increase its length by calling <b>gd_alter_carray</b>(3), or another equivalent function.</p>
<p>The <i>data_type</i> argument should be one of the following symbols, which indicates the type of the data pointed to by <i>data_in</i>:</p> <dl> 
<dt><b>GD_UINT8</b></dt> 
<dd>unsigned 8-bit integer</dd> 
<dt><b>GD_INT8</b></dt> 
<dd>signed (two's complement) 8-bit integer</dd> 
<dt><b>GD_UINT16</b></dt> 
<dd>unsigned 16-bit integer</dd> 
<dt><b>GD_INT16</b></dt> 
<dd>signed (two's complement) 16-bit integer</dd> 
<dt><b>GD_UINT32</b></dt> 
<dd>unsigned 32-bit integer</dd> 
<dt><b>GD_INT32</b></dt> 
<dd>signed (two's complement) 32-bit integer</dd> 
<dt><b>GD_UINT64</b></dt> 
<dd>unsigned 64-bit integer</dd> 
<dt><b>GD_INT64</b></dt> 
<dd>signed (two's complement) 64-bit integer</dd> 
<dt><b>GD_FLOAT32</b></dt> 
<dd>IEEE-754 standard 32-bit single precision floating point number</dd> 
<dt><b>GD_FLOAT64</b></dt> 
<dd>IEEE-754 standard 64-bit double precision floating point number</dd> 
<dt><b>GD_COMPLEX64</b></dt> 
<dd>C99-conformant 64-bit single precision complex number</dd> 
<dt><b>GD_COMPLEX128</b></dt> 
<dd>C99-conformant 128-bit double precision complex number</dd>
</dl> <p>The type of the input data need not be the same as the storage type of the field. Type conversion will be performed as necessary to return the requested type. The <i>dirfile</i> argument must point to a valid DIRFILE object previously created by a call to <b>gd_open</b>(3).</p>
 <h2>RETURN VALUE</h2>
<p>On success, <b>gd_put_carray</b>(), <b>gd_put_carray_slice</b>() and <b>gd_put_constant</b>() return zero. On error, they return a negative-valued error code. Possible error codes are:</p>
<dl> 
<dt><b>GD_E_ACCMODE</b></dt> 
<dd>The specified <i>dirfile</i> was opened read-only.</dd> 
<dt><b>GD_E_ALLOC</b></dt> 
<dd>The library was unable to allocate memory.</dd> 
<dt><b>GD_E_BAD_CODE</b></dt> 
<dd>The field specified by <i>field_code</i> was not found in the database.</dd> 
<dt><b>GD_E_BAD_DIRFILE</b></dt> 
<dd>The supplied <i>dirfile</i> was invalid.</dd> 
<dt><b>GD_E_BAD_FIELD_TYPE</b></dt> 
<dd>The supplied <i>field_code</i> was not a <b>CONST</b> nor a <b>CARRAY</b>.</dd> 
<dt><b>GD_E_BAD_TYPE</b></dt> 
<dd>An invalid <i>data_type</i> was specified.</dd> 
<dt><b>GD_E_BOUNDS</b></dt> 
<dd>A request for data beyond the end of the field was made.</dd> 
<dt><b>GD_E_INTERNAL_ERROR</b></dt> 
<dd>An internal error occurred in the library while trying to perform the task. This indicates a bug in the library. Please report the incident to the maintainer.</dd> 
<dt><b>GD_E_PROTECTED</b></dt> 
<dd>The fragment containing the constant was protected from change.</dd>
</dl>
<p>The error code is also stored in the <b>DIRFILE</b> object and may be retrieved after this function returns by calling <b>gd_error</b>(3). A descriptive error string for the error may be obtained by calling <b>gd_error_string</b>(3).</p>
 <h2>HISTORY</h2>
<p>The <b>put_constant</b>() function appeared in GetData-0.4.0.</p>
<p>In GetData-0.7.0, this function was renamed to <b>gd_put_constant</b>(). The functions <b>gd_put_carray</b>() and <b>gd_put_carray_slice</b>() functions also appeared in this release.</p>
<p>In GetData-0.10.0, the error return from this function changed from -1 to a negative-valued error code.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-dirfile/">dirfile</a>(5), <b>gd_array_len</b>(3), <b>gd_carrays</b>(3), <b>gd_error</b>(3), <b>gd_error_string</b>(3), <b>gd_get_carray_slice</b>(3), <b>gd_open</b>(3), <b>gd_put_constant</b>(3)</p>

---
title: "gd_get_carray_slice(3)"
name: "gd_get_carray_slice"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_get_carray_slice/"
description: "gd_get_carray, gd_get_carray_slice, gd_get_constant – retrieve CONST or CARRAY data from a Dirfile database"
---

<p>gd_get_carray, gd_get_carray_slice, gd_get_constant – retrieve CONST or CARRAY data from a Dirfile database</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
int gd_get_carray_slice(DIRFILE *dirfile, const char *field_code, unsigned int start, size_t len, gd_type_t return_type, void *data_out);
int gd_get_carray(DIRFILE *dirfile, const char *field_code, gd_type_t return_type, void *data_out);
int gd_get_constant(DIRFILE *dirfile, const char *field_code, gd_type_t return_type, void *data_out);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_get_carray_slice</b>() function queries a <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5) database specified by <i>dirfile</i> for the <b>CONST</b> or <b>CARRAY</b> scalar <i>field_code</i>, which may contain a representation suffix. The data in the field is converted to the data type specified by <i>return_type</i>, and stored in the user-supplied buffer <i>data_out</i>. The first element of the field stored is given by <i>start</i>, and the number of elements stored is given by <i>len</i>.</p>
<p>The <b>gd_get_carray</b>() function behaves similarly, except it returns the entire field, as if <b>gd_get_carray_slice</b>() were called with <i>start</i> equal to zero and <i>len</i> equal to the value returned by <b>gd_array_len</b>(3). The <b>gd_get_constant</b>() function is equivalent to calling <b>gd_get_carray_slice</b>() with <i>start</i> equal to zero and <i>len</i> equal to one.</p>
<p>The <i>dirfile</i> argument must point to a valid DIRFILE object previously created by a call to <b>gd_open</b>(3). The argument <i>data_out</i> must point to a valid memory location of sufficient size to hold all the requested data of the return type specified. The number of elements returned by <b>gd_get_carray</b>() may be obtained by calling <b>gd_array_len</b>(3). Unlike <b>gd_getdata</b>(3), calling <b>gd_get_carray_slice</b>() never results in a short read; attempting to read past the end of the field will result in an error, and no data will be returned.</p>
<p>The <i>return_type</i> argument should be one of the following symbols, which indicates the desired return type of the data:</p> <dl> 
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
<dt><b>GD_NULL</b></dt> 
<dd>the null type: the database is queried as usual, but no data is returned. In this case, <i>data_out</i> is ignored and may be NULL.</dd>
</dl> <p>The return type of the field need not be the same as the type of the data stored in the database. Type conversion will be performed as necessary to return the requested type. If the <i>field_code</i> does not indicate a representation, but conversion from a complex value to a purely real one is required, only the real portion of the requested vector will be returned.</p>
 <h2>RETURN VALUE</h2>
<p>On success, <b>gd_get_carray</b>(), <b>gd_get_carray_slice</b>(), and <b>gd_get_constant</b>() return zero. On error, they return a negative-valued error code. Possible error codes are:</p>
<dl> 
<dt><b>GD_E_ALLOC</b></dt> 
<dd>The library was unable to allocate memory.</dd> 
<dt><b>GD_E_BAD_CODE</b></dt> 
<dd>The field specified by <i>field_code</i> was not found in the database.</dd> 
<dt><b>GD_E_BAD_DIRFILE</b></dt> 
<dd>An invalid <i>dirfile</i> was supplied.</dd> 
<dt><b>GD_E_BAD_FIELD_TYPE</b></dt> 
<dd>The supplied <i>field_code</i> was not a <b>CONST</b> nor <b>CARRAY</b>.</dd> 
<dt><b>GD_E_BAD_TYPE</b></dt> 
<dd>An invalid <i>return_type</i> was specified.</dd> 
<dt><b>GD_E_BOUNDS</b></dt> 
<dd>A request for data beyond the end of the field was made.</dd> 
<dt><b>GD_E_INTERNAL_ERROR</b></dt> 
<dd>An internal error occurred in the library while trying to perform the task. This indicates a bug in the library. Please report the incident to the maintainer.</dd>
</dl>
<p>The error code is also stored in the <b>DIRFILE</b> object and may be retrieved after this function returns by calling <b>gd_error</b>(3). A descriptive error string for the error may be obtained by calling <b>gd_error_string</b>(3).</p>
 <h2>HISTORY</h2>
<p>The <b>get_constant</b>() function appeared in GetData-0.4.0.</p>
<p>In GetData-0.7.0, this function was renamed to <b>gd_get_constant</b>(). In this release, the <b>gd_get_carray</b>() and <b>gd_get_carray_slice</b>() functions also appeared.</p>
<p>In GetData-0.10.0, the error return from these functions changed from -1 to a negative-valued error code.</p>
 <h2>SEE ALSO</h2>
<p><b>gd_array_len</b>(3), <b>gd_carrays</b>(3), <b>gd_error</b>(3), <b>gd_error_string</b>(3), <b>gd_open</b>(3), <b>gd_put_carray_slice</b>(3), <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5)</p>

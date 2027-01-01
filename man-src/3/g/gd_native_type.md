---
title: "gd_native_type(3)"
name: "gd_native_type"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_native_type/"
description: "gd_native_type – returns the native data type of a field in a Dirfile"
---

<p>gd_native_type – returns the native data type of a field in a Dirfile</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
gd_type_t gd_native_type(DIRFILE *dirfile, const char *field_code);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_native_type</b>() function queries a <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5) database specified by <i>dirfile</i> and determines the native type of data specified by <i>field_code</i>, which may contain a representation suffix.</p>
<p>The <i>dirfile</i> argument must point to a valid DIRFILE object previously created by a call to <b>gd_open</b>(3).</p>
<p>The native data type of a field of a given entry type is calculated as:</p>
<p><b>BIT</b></p>
<dl> 
<dt><b>INDEX</b></dt> 
<dd><b>GD_UINT64</b>;</dd>
</dl>
<p><b>CONST</b></p>
<dl> 
<dt><b>CARRAY</b></dt> 
<dd>the data type of the field;</dd>
</dl>
<p><b>DIVIDE</b></p>
<dl> 
<dt><b>MULTIPLY</b></dt> 
<dd>if either input field is complex valued: <b>GD_COMPLEX128</b>, otherwise: <b>GD_FLOAT64</b>;</dd> 
<dt><b>INDIR</b></dt> 
<dd>the data type of the input <b>CARRAY</b>;</dd>
</dl>
<p><b>LINCOM</b></p>
<dl> 
<dt><b>POLYNOM</b></dt> 
<dd>if any of the scalar parameters is complex valued, or if the native data type of any of the input fields is complex valued: <b>GD_COMPLEX128</b>, otherwise: <b>GD_FLOAT64</b>;</dd> 
<dt><b>LINTERP</b></dt> 
<dd>if the look-up table is complex valued: <b>GD_COMPLEX128</b>, otherwise: <b>GD_FLOAT64</b>;</dd>
</dl>
<p><b>MPLEX</b></p>
<dl> 
<dt><b>WINDOW</b></dt> 
<dd>the native data type of the data field;</dd> 
<dt><b>PHASE</b></dt> 
<dd>the native data type of the input field;</dd> 
<dt><b>RAW</b></dt> 
<dd>the data type of the raw data on disk;</dd> 
<dt><b>RECIP</b></dt> 
<dd>if the dividend or the native data type of the input field is complex valued: <b>GD_COMPLEX128</b>, otherwise: <b>GD_FLOAT64</b>;</dd>
</dl>
<p><b>SARRAY</b></p>
<p><b>SINDIR</b></p>
<dl> 
<dt><b>STRING</b></dt> 
<dd><b>GD_STRING</b>;</dd> 
<dt><b>SBIT</b></dt> 
<dd><b>GD_INT64</b>.</dd>
</dl>
<p>Furthermore, if the supplied <i>field_code</i> contains a representation suffix, and the native data type of the field is complex valued, the native type returned will be the corresponding real valued type.</p>
 <h2>RETURN VALUE</h2>
<p>Upon successful completion, <b>gd_native_type</b>() returns the native data type of the field code specified. This will equal one of the symbols:</p>
<dl> 
 
<dd><b>GD_UINT8</b>, <b>GD_INT8</b>, <b>GD_UINT16</b>, <b>GD_INT16</b>, <b>GD_UINT32</b>, <b>GD_INT32</b>, <b>GD_FLOAT32</b>, <b>GD_FLOAT64</b>, <b>GD_COMPLEX64</b>, <b>GD_COMPLEX128</b>, <b>GD_STRING</b>.</dd>
</dl>
<p>The meanings of these symbols are explained in the <b>gd_getdata</b>(3) manual page.</p>
<p>On error, this function returns <b>GD_UNKNOWN</b> and stores a negative-valued error code in the <b>DIRFILE</b> object which may be retrieved by a subsequent call to <b>gd_error</b>(3). Possible error codes are:</p>
<dl> 
<dt><b>GD_E_ALLOC</b></dt> 
<dd>The library was unable to allocate memory.</dd> 
<dt><b>GD_E_BAD_CODE</b></dt> 
<dd>The field specified by <i>field_code</i> or one of the fields it uses as input was not found in the database.</dd> 
<dt><b>GD_E_BAD_DIRFILE</b></dt> 
<dd>The supplied dirfile was invalid.</dd> 
<dt><b>GD_E_DIMENSION</b></dt> 
<dd>A scalar field was found where a vector field was expected.</dd> 
<dt><b>GD_E_IO</b></dt> 
<dd>An error occurred while trying to read a LINTERP table from disk.</dd> 
<dt><b>GD_E_LUT</b></dt> 
<dd>A LINTERP table was malformed.</dd> 
<dt><b>GD_E_RECURSE_LEVEL</b></dt> 
<dd>Too many levels of recursion were encountered while trying to resolve <i>field_code</i>. This usually indicates a circular dependency in field specification in the dirfile.</dd>
</dl>
<p>A descriptive error string for the error may be obtained by calling <b>gd_error_string</b>(3).</p>
 <h2>HISTORY</h2>
<p>The <b>get_native_type</b>() function appeared in GetData-0.6.0. The return type for <b>STRING</b> fields was <b>GD_NULL</b>.</p>
<p>In GetData-0.7.0, this function was renamed to <b>gd_native_type</b>().</p>
<p>Before GetData-0.10.0, the return type for <b>STRING</b> fields was <b>GD_NULL</b>.</p>
 <h2>SEE ALSO</h2>
<p><b>gd_error</b>(3), <b>gd_error_string</b>(3) <b>gd_getdata</b>(3), <b>gd_open</b>(3), <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5)</p>

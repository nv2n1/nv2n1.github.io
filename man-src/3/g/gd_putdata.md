---
title: "gd_putdata(3)"
name: "gd_putdata"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_putdata/"
description: "gd_putdata – write data to a Dirfile database"
---

<p>gd_putdata – write data to a Dirfile database</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
size_t gd_putdata(DIRFILE *dirfile, const char *field_code, off_t first_frame, off_t first_sample, size_t num_frames, size_t num_samples, gd_type_t data_type, const void *data_in);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_putdata</b>() function writes data to a <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5) database specified by <i>dirfile</i> for the field <i>field_code</i>, which may not contain a representation suffix. It writes <i>num_frames</i> frames plus <i>num_samples</i> samples to this field, starting <i>first_sample</i> samples past frame <i>first_frame</i>. The data is read from the user-supplied buffer <i>data_in,</i> which is has a data type specified by <i>data_type</i>. This interface cannot write to field representations.</p>
<p>The <i>dirfile</i> argument must point to a valid DIRFILE object previously created by a call to <b>gd_open</b>(3).</p>
<p>Unless using <b>GD_HERE</b> (see below), the first sample written will be</p>
<p><i>first_frame</i> * <i>samples_per_frame</i> + <i>first_sample</i></p><p>as measured from the start of the dirfile, where <i>samples_per_frame</i> is the number of samples per frame as returned by <b>gd_spf</b>(3). The number of samples which <b>gd_putdata</b>() attempts to write is, similarly,</p><p><i>num_frames</i> * <i>samples_per_frame</i> + <i>num_samples</i>.</p><p>Although calling <b>gd_putdata</b>() using both samples and frames is possible, the function is typically called with either <i>num_samples</i> and <i>first_sample</i>, or <i>num_frames</i> and <i>first_frames</i>, equal to zero.</p><p>Instead of explicitly specifying the origin of the write, the caller may pass the special symbol <b>GD_HERE</b> as <i>first_frame</i>. This will result in the write occurring at the current position of the I/O pointer for the field (see <b>gd_getdata</b>(3) for a discussion of I/O pointers). In this case, the value of <i>first_sample</i> is ignored.</p>
<p>The <i>data_type</i> argument should be one of the following symbols, which indicates the type of the input data:</p> <dl> 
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
</dl> <p>The type of the input data need not be the same as the type of the data stored in the database. Type conversion will be performed as necessary to write the appropriate type. The argument <i>data_in</i> must point to a valid memory location of containing all the data to be written.</p>
<p>Upon successful completion, the I/O pointer of the field will be on the sample immediately following the last sample written, if possible. On error, the position of the I/O pointer is not specified.</p>
 <h2>RETURN VALUE</h2>
<p>In all cases, <b>gd_putdata</b>() returns the number of samples (not bytes) successfully written to the database, which may be zero if an error has occurred.</p>
<p>On error, this function returns zero and stores a negative-valued error code in the <b>DIRFILE</b> object which may be retrieved by a subsequent call to <b>gd_error</b>(3). Possible error codes are:</p>
<dl> 
<dt><b>GD_E_ACCMODE</b></dt> 
<dd>The specified <i>dirfile</i> was opened read-only.</dd> 
<dt><b>GD_E_ALLOC</b></dt> 
<dd>The library was unable to allocate memory.</dd> 
<dt><b>GD_E_BAD_CODE</b></dt> 
<dd>The field specified by <i>field_code</i>, or one of the fields it uses for input, was not found in the database.</dd> 
<dt><b>GD_E_BAD_DIRFILE</b></dt> 
<dd>An invalid <i>dirfile</i> was supplied.</dd> 
<dt><b>GD_E_BAD_FIELD_TYPE</b></dt> 
<dd>Either the field specified by <i>field_code</i>, or one of the fields it uses for input, was of <b>MULTIPLY</b>, <b>DIVIDE</b>, <b>WINDOW</b>, <b>INDIR</b>, or <b>SINDIR</b> type, or a <b>LINCOM</b> with more than one input field, or a <b>POLYNOM</b> with quadratic or higer terms. Alternately, the caller may have attempted to write to the implicit INDEX field, which is not possible.</dd> 
<dt><b>GD_E_BAD_TYPE</b></dt> 
<dd>An invalid <i>data_type</i> was specified.</dd> 
<dt><b>GD_E_DIMENSION</b></dt> 
<dd>The field specified by <i>field_code</i> was not a vector field. The caller should use <b>gd_put_carray</b>(3), <b>gd_put_constant</b>(3), or <b>gd_put_string</b>(3) instead. Or, a scalar field was found where a vector field was expected in the definition of <i>field_code</i>.</dd> 
<dt><b>GD_E_DOMAIN</b></dt> 
<dd>An attempt was made to write to a <b>LINTERP</b> field with a look-up table which was not monotonic or not purely real.</dd> 
<dt><b>GD_E_INTERNAL_ERROR</b></dt> 
<dd>An internal error occurred in the library while trying to perform the task. This indicates a bug in the library. Please report the incident to the maintainer.</dd> 
<dt><b>GD_E_IO</b></dt> 
<dd>An error occurred while trying to open, read from, or write to a file on disk containing a raw field or a <b>LINTERP</b> table.</dd> 
<dt><b>GD_E_LUT</b></dt> 
<dd>A <b>LINTERP</b> table was malformed.</dd> 
<dt><b>GD_E_PROTECTED</b></dt> 
<dd>The data of the <b>RAW</b> field backing <i>field_code</i> was protected from change by a /PROTECT directive.</dd> 
<dt><b>GD_E_RANGE</b></dt> 
<dd>An attempt was made to write data either before the beginning-of-frame marker for <i>field_code</i>, or the raw field it depends on, or else outside the addressable Dirfile range (more than 2**63 samples beyond the start of the Dirfile).</dd> 
<dt><b>GD_E_RECURSE_LEVEL</b></dt> 
<dd>Too many levels of recursion were encountered while trying to resolve <i>field_code</i>. This usually indicates a circular dependency in field specification in the dirfile.</dd> 
<dt><b>GD_E_UNSUPPORTED</b></dt> 
<dd>Reading from dirfiles with the encoding scheme of the specified dirfile is not supported by the library. See <a href="/docs/linux/man/5-dirfile-encoding/">dirfile-encoding</a>(5) for details on dirfile encoding schemes.</dd>
</dl>
<p>A descriptive error string for the error may be obtained by calling <b>gd_error_string</b>(3).</p>
 <h2>NOTES</h2>
<p>When operating on a platform whose <b>size_t</b> is <i>N</i>-bytes wide, a single call of <b>gd_putdata</b>() will never write more than (2**(<i>N</i>-<i>M</i>) - 1) samples, where <i>M</i> is the size, in bytes, of the largest data type used to calculate the stored field. If a larger request is specified, less data than requested will be written, without raising an error. This limit is imposed even when <i>data_type</i> is <b>GD_NULL</b> (i.e., even when no actual I/O or calculation occurs). In all cases, the actual amount of data is returned.</p>
 <h2>HISTORY</h2>
<p>The <b>putdata</b>() function appeared in GetData-0.3.0.</p>
<p>In GetData-0.7.0, this function was renamed to <b>gd_getdata</b>().</p>
<p>The <b>GD_HERE</b> symbol used for sequential writes appeared in GetData-0.8.0.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-gd_size/">GD_SIZE</a></b>(3), <b>gd_error</b>(3), <b>gd_error_string</b>(3), <b>gd_getdata</b>(3), <b>gd_open</b>(3), <b>gd_put_carray</b>(3), <b>gd_put_constant</b>(3), <b>gd_put_sarray</b>(3), <b>gd_put_string</b>(3), <b>gd_seek</b>(3), <b>gd_spf</b>(3), <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5), <a href="/docs/linux/man/5-dirfile-encoding/">dirfile-encoding</a>(5)</p>

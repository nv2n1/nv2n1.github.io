---
title: "gd_getdata(3)"
name: "gd_getdata"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_getdata/"
description: "gd_getdata – retrieve data from a Dirfile database"
---

<p>gd_getdata – retrieve data from a Dirfile database</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
size_t gd_getdata(DIRFILE *dirfile, const char *field_code, off_t first_frame, off_t first_sample, size_t num_frames, size_t num_samples, gd_type_t return_type, void *data_out);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_getdata</b>() function queries a <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5) database specified by <i>dirfile</i> for the field <i>field_code</i>. It fetches <i>num_frames</i> frames plus <i>num_samples</i> samples from this field, starting <i>first_sample</i> samples past frame <i>first_frame</i>. The data is converted to the data type specified by <i>return_type</i>, and stored in the user-supplied buffer <i>data_out</i>.</p>
<p>The <i>field_code</i> may contain one of the representation suffixes listed in <a href="/docs/linux/man/5-dirfile-format/">dirfile-format</a>(5). If it does, <b>gd_getdata</b>() will compute the appropriate complex norm before returning the data.</p>
<p>The <i>dirfile</i> argument must point to a valid DIRFILE object previously created by a call to <b>gd_open</b>(3). The argument <i>data_out</i> must point to a valid memory location of sufficient size to hold all data requested.</p>
<p>Unless using <b>GD_HERE</b> (see below), the first sample returned will be</p>
<dl> 
 
<dd><i>first_frame</i> * <i>samples_per_frame</i> + <i>first_sample</i></dd>
</dl>
<p>as measured from the start of the dirfile, where <i>samples_per_frame</i> is the number of samples per frame as returned by <b>gd_spf</b>(3). The number of samples fetched is, similarly,</p>
<dl> 
 
<dd><i>num_frames</i> * <i>samples_per_frame</i> + <i>num_samples</i>.</dd>
</dl>
<p>Although calling <b>gd_getdata</b>() using both samples and frames is possible, the function is typically called with either <i>num_samples</i> and <i>first_sample</i>, or <i>num_frames</i> and <i>first_frames</i>, equal to zero.</p>
<p>Instead of explicitly specifying the origin of the read, the caller may pass the special symbol <b>GD_HERE</b> as <i>first_frame</i>. This will result in the read occurring at the current position of the I/O pointer for the field (see <b>GetData I/O Pointers</b> below for a discussion of field I/O pointers). In this case, the value of <i>first_sample</i> is ignored.</p>
<p>When reading a <b>SINDIR</b> field, <i>return_type</i> must be <b>GD_STRING</b>. For all other field types, the <i>return_type</i> argument should be one of the following symbols, which indicates the desired return type of the data:</p> <dl> 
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
</dl> <p>The return type of the data need not be the same as the type of the data stored in the database. Type conversion will be performed as necessary to return the requested type. If the <i>field_code</i> does not indicate a representation, but conversion from a complex value to a purely real one is required, only the real portion of the requested vector will be returned.</p>
<p>Upon successful completion, the I/O pointer of the field will be on the sample immediately following the last sample returned, if possible. On error, the position of the I/O pointer is not specified, and may not even be well defined.</p>
 <h3>Behaviour While Reading Specific Field Types</h3>
<dl> 
<dt><b>MPLEX</b>:</dt> 
<dd>Reading an <b>MPLEX</b> field typically requires GetData to read data before the range returned in order to determine the value of the first sample returned. This can become expensive if the encoding of the underlying RAW data does not support seeking backwards (which is true of most compression encodings). How much preceding data GetData searches for the initial value of the returned data can be adjusted, or the lookback disabled completely, using <b>gd_mplex_lookback</b>(3). If the initial value of the field is not found in the data searched, GetData will fill the returned vector, up to the next available sample of the mulitplexed field, with zero for integer return types, or IEEE-754-conforming NaN (not-a-number) for floating point return types, as it does when providing data before the beginning-of-field. <p>GetData caches the value of the last sample from every <b>MPLEX</b> it reads so that a subsequent read of the field starting from the following sample (either through an explicit starting sample given by the caller or else implicitly using <b>GD_HERE</b>) will not need to scan the field backwards. This cache is invalidated if a different return type is used, or if an intervening operation moves the field's I/O pointer.</p>  </dd> 
<dt><b>SINDIR</b>:</dt> 
<dd>The only allowed <i>return_type</i> when reading <b>SINDIR</b> data is <b>GD_STRING</b>. The <i>data</i> argument should be of type <b>const char **</b>, and be large enough to hold one pointer for each sample requested. It will be filled with pointers to read-only string data. The caller should not free the returned string pointers. For convenience when allocating buffers, the <b>GD_STRING</b> constant has the property: <b>GD_SIZE(GD_STRING) == sizeof(</b><i>const char *</i><b>).</b> On samples where the index vector is out of range of the <b>SARRAY</b>, and also on samples before the index vector's frame offset, the value stored in <i>data</i> will be the NULL pointer.  </dd> 
<dt><b>PHASE</b>:</dt> 
<dd>A forward-shifted <b>PHASE</b> field will always encounter the end-of-field marker before its input field does. This has ramifications when reading streaming data with <b>gd_getdata</b>() and using <b>gd_nframes</b>(3) to gauge field lengths (that is: a forward-shifted <b>PHASE</b> field always has less data in it than <b>gd_nframes</b>(3) implies that it does). As with any other field, <b>gd_getdata</b>() will return a short count whenever a read from a <b>PHASE</b> field encounters the end-of-field marker. <p>Backward-shifted <b>PHASE</b> fields do not suffer from this problem, since <b>gd_getdata</b>() pads reads past the beginning-of-field marker with NaN or zero as appropriate. Database creators who wish to use the <b>PHASE</b> field type with streaming data are encouraged to work around this limitation by only using backward-shifted <b>PHASE</b> fields, by writing <b>RAW</b> data at the maximal frame lag, and then back-shifting all data which should have been written earlier. Another possible work-around is to write systematically less data to the reference <b>RAW</b> field in proportion to the maximal forward phase shift. This method will work with applications which respect the database size reported by <b>gd_nframes</b>(3) resulting in these applications effectively ignoring all frames past the frame containing the maximally forward-shifted <b>PHASE</b> field's end-of-field marker.</p>  </dd> 
<dt><b>WINDOW</b>:</dt> 
<dd>The samples of a <b>WINDOW</b> for which the field conditional is false will be filled with either zero for integer return types, or IEEE-754-conforming NaN (not-a-number) for floating point return types.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>In all cases, <b>gd_getdata</b>() returns the number of samples (not bytes) successfully read from the database. If the end-of-field is encountered before the requested number of samples have been read, a short count will result. this is not an error.</p>
<p>Requests for data before the beginning-of-field marker, which may have been shifted from frame zero by a <b>PHASE</b> field or <b>/FRAMEOFFSET</b> directive, will result in the the data being padded at the front by NaN or zero, depending on whether the return type is of floating point or integral type.</p>
<p>On error, this function returns zero and stores a negative-valued error code in the <b>DIRFILE</b> object which may be retrieved by a subsequent call to <b>gd_error</b>(3). Possible error codes are:</p>
<dl> 
<dt><b>GD_E_ALLOC</b></dt> 
<dd>The library was unable to allocate memory.</dd> 
<dt><b>GD_E_BAD_CODE</b></dt> 
<dd>The field specified by <i>field_code</i>, or one of the fields it uses for input, was not found in the database.</dd> 
<dt><b>GD_E_BAD_DIRFILE</b></dt> 
<dd>An invalid <i>dirfile</i> was supplied.</dd> 
<dt><b>GD_E_BAD_SCALAR</b></dt> 
<dd>A scalar field used in the definition of the field was not found, or was not of scalar type.</dd> 
<dt><b>GD_E_BAD_TYPE</b></dt> 
<dd>An invalid <i>return_type</i> was specified.</dd> 
<dt><b>GD_E_DIMENSION</b></dt> 
<dd>The supplied <i>field_code</i> referred to a <b>CONST</b>, <b>CARRAY</b>, or <b>STRING</b> field. The caller should use <b>gd_get_constant</b>(3),  or <b>gd_get_string</b>(3) instead. Or, a scalar field was found where a vector field was expected in the definition of <i>field_code</i> or one of its inputs.</dd> 
<dt><b>GD_E_DOMAIN</b></dt> 
<dd>An immediate read was attempted using <b>GD_HERE</b>, but the I/O pointer of the field was not well defined because two or more of the field's inputs did not agree as to the location of the I/O pointer.</dd> 
<dt><b>GD_E_INTERNAL_ERROR</b></dt> 
<dd>An internal error occurred in the library while trying to perform the task. This indicates a bug in the library. Please report the incident to the maintainer.</dd> 
<dt><b>GD_E_IO</b></dt> 
<dd>An error occurred while trying to open or read from a file on disk containing a raw field or LINTERP table.</dd> 
<dt><b>GD_E_LUT</b></dt> 
<dd>A LINTERP table was malformed.</dd> 
<dt><b>GD_E_RANGE</b></dt> 
<dd>An attempt was made to read data outside the addressable Dirfile range (more than 2**63 samples past the start of the dirfile).</dd> 
<dt><b>GD_E_RECURSE_LEVEL</b></dt> 
<dd>Too many levels of recursion were encountered while trying to resolve <i>field_code</i>. This usually indicates a circular dependency in field specification in the dirfile.</dd> 
<dt><b>GD_E_UNKNOWN_ENCODING</b></dt> 
<dd>The encoding scheme of a RAW field could not be determined. This may also indicate that the binary file associated with the RAW field could not be found.</dd> 
<dt><b>GD_E_UNSUPPORTED</b></dt> 
<dd>Reading from dirfiles with the encoding scheme of the specified dirfile is not supported by the library. See <a href="/docs/linux/man/5-dirfile-encoding/">dirfile-encoding</a>(5) for details on dirfile encoding schemes.</dd>
</dl>
<p>A descriptive error string for the error may be obtained by calling <b>gd_error_string</b>(3).</p>
 <h2>NOTES</h2>
<p>To save memory, <b>gd_getdata</b>() uses the memory pointed to by <i>data_out</i> as scratch space while computing derived fields. As a result, if an error is encountered during the computation, the contents of this memory buffer are unspecified, and may have been modified by this call, even though <b>gd_getdata</b>() will report zero samples returned on error.</p>
<p>Reading slim-compressed data (see defile-encoding(5)), may cause unexpected memory usage. This is because slimlib internally caches open decompressed files as they are read, and GetData doesn't close data files between <b>gd_getdata</b>() calls for efficiency's sake. Memory used by this internal slimlib buffer can be reclaimed by calling <b>gd_raw_close</b>(3) on fields when finished reading them.</p>
<p>When operating on a platform whose <b>size_t</b> is <i>N</i>-bytes wide, a single call of <b>gd_getdata</b>() will never return more than (2**(<i>N</i>-1) - 1) samples. The request will be truncated at (2**(<i>N</i>-<i>M</i>) - 1) samples, where <i>M</i> is the size, in bytes, of the largest data type used to calculate the returned field. If a larger request is specified, less data than requested will be returned, without raising an error. This limit is imposed even when <i>return_type</i> is <b>GD_NULL</b> or when reading from the <i>INDEX</i> field (i.e., even when no actual I/O or calculation occurs). In all cases, the actual amount of data is returned.</p>
 <h2>GETDATA I/O POINTERS</h2>
<p>This is a general discussion of field I/O pointers in the GetData library, and contains information not directly applicable to <b>gd_getdata</b>().</p>
<p>Every <b>RAW</b> field in an open Dirfile has an <i>I/O pointer</i> which indicates the library's current read and write poisition in the field. These I/O pointers are useful when performing sequential reads or writes on Dirfile fields (see <b>GD_HERE</b> in the description above). The value of the I/O pointer of a field is reported by <b>gd_tell</b>(3).</p>
<p>Derived fields have virtual I/O pointers arising from the I/O pointers of their input fields. These virtual I/O pointers may be valid (when all input fields agree on their position in the dirfile) or invalid (when the input fields are not in agreement). The I/O pointer of some derived fields is <i>always</i> invalid. The usual reason for this is the derived field simultaneously reading from two different places in the same <b>RAW</b> field. For example, given the following Dirfile metadata specification:</p>

<p>a <b>RAW UINT8</b> 1
<br/>
b <b>PHASE</b> a 1
<br/>
c <b>LINCOM</b> 2 a 1 0 b 1 0</p>
<p>the derived field <i>c</i> never has a valid I/O pointer, since any particular sample of <i>c</i> ultimately involves reading from more than one place in the <b>RAW</b> field <i>a</i>. Attempting to perform sequential reads or writes (with <b>GD_HERE</b>) on a derived field when its I/O pointer is invalid will result in an error (specifically, <b>GD_E_DOMAIN</b>).</p>
<p>The implicit <i>INDEX</i> field has an effective I/O pointer than mostly behaves like a true <b>RAW</b> field I/O pointer, except that it permits simultaneous reads from multiple locations. So, given the following metadata specification:</p>

<p>d <b>PHASE</b> INDEX 1
<br/>
e <b>LINCOM</b> 2 INDEX 1 0 d 1 0</p>
<p>the I/O pointer of the derived field <i>e</i> will always be valid, unlike the similarly defined <i>c</i> above. The virtual I/O pointer of a derived field will change in response to movement of the <b>RAW</b> I/O pointers underlying the derived fields inputs, and vice versa: moving the I/O pointer of a derived field will move the I/O pointer of the <b>RAW</b> fields from which it ultimately derives. As a result, the I/O pointer of any particular field may move in unexpected ways if multiple fields are manipulated at the same time.</p>
<p>When a Dirfile is first opened, the I/O pointer of every <b>RAW</b> field is set to the beginning-of-frame (the value returned by <b>gd_bof</b>(3)), as is the I/O pointer of any newly-created <b>RAW</b> field.</p>
<p>The following library calls cause I/O pointers to move:</p>
<dl> 
<dt><b>gd_getdata</b>() and <b>gd_putdata</b>(3)</dt> 
<dd>These functions move the I/O pointer of affected fields to the sample immediately following the last sample read or written, both when performed at an absolutely specified position and when called for a sequential read or write using <b>GD_HERE</b>. When reading a derived field which simultaneously reads from more than one place in a <b>RAW</b> field (such as <i>c</i> above), the position of that <b>RAW</b> field's I/O pointer is unspecified (that is: it is not specified which input field is read first).</dd> 
<dt><b>gd_seek</b>(3)</dt> 
<dd>This function is used to manipulate I/O pointers directly.</dd> 
<dt><b>gd_flush</b>(3) and <b>gd_raw_close</b>(3)</dt> 
<dd>These functions set the I/O pointer of any <b>RAW</b> field which is closed back to the beginning-of-field.</dd> 
<dt><i>calls which result in modifications to raw data files:</i></dt> 
<dd>this may happen when calling any of: <b>gd_alter_encoding</b>(3), <b>gd_alter_endianness</b>(3), <b>gd_alter_frameoffset</b>(3), <b>gd_alter_entry</b>(3), <b>gd_alter_raw</b>(3), <b>gd_alter_spec</b>(3), <b>gd_malter_spec</b>(3), <b>gd_move</b>(3), or <b>gd_rename</b>(3); these functions close affected <b>RAW</b> fields before making changes to the raw data files, and so reset the corresponding I/O pointers to the beginning-of-field.  </dd>
</dl>
<p>In general, when these calls fail, the I/O pointers of affected fields may be anything, even out-of-bounds or invalid. After an error, the caller should issue an explicit <b>gd_seek</b>(3) to repoisition I/O pointers before attempting further sequential operations.</p>
 <h2>HISTORY</h2>
<p>The function <b>getdata</b>() appeared in GetData-0.3.0.</p>
<p>The <b>GD_COMPLEX64</b> and <b>GD_COMPLEX128</b> data types appeared in GetData-0.6.0.</p>
<p>In GetData-0.7.0, this function was renamed to <b>gd_getdata</b>().</p>
<p>The <b>GD_HERE</b> symbol used for sequential reads appeared in GetData-0.8.0.</p>
<p>The <b>GD_STRING</b> data type appeared in GetData-0.10.0.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-gd_size/">GD_SIZE</a></b>(3), <b>gd_error</b>(3), <b>gd_error_string</b>(3), <b>gd_get_constant</b>(3), <b>gd_get_string</b>(3), <b>gd_mplex_lookback</b>(3), <b>gd_nframes</b>(3), <b>gd_open</b>(3), <b>gd_raw_close</b>(3), <b>gd_seek</b>(3), <b>gd_spf</b>(3), <b>gd_putdata</b>(3), <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5), <a href="/docs/linux/man/5-dirfile-encoding/">dirfile-encoding</a>(5)</p>

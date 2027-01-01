---
title: "gd_seek(3)"
name: "gd_seek"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_seek/"
description: "gd_seek – reposition a Dirfile field pointer"
---

<p>gd_seek – reposition a Dirfile field pointer</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
off_t gd_seek(DIRFILE *dirfile, const char *field_code, off_t frame_num, off_t sample_num, int flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_seek</b>() function changes the position of the I/O pointer associated with the field <i>field_code</i> in the <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5) database specified by <i>dirfile</i>. In normal operation, <b>gd_seek</b>() advances the field I/O pointer <i>frame_num</i> frames plus <i>sample_num</i> samples from the origin point specified in <i>flags</i>, which should contain one of <b>GD_SEEK_SET</b>, <b>GD_SEEK_CUR</b>, or <b>GD_SEEK_END</b>, indicating, respectively, sample zero, the current position of the field pointer, and the location of the end-of-field marker (see <b>gd_eof</b>(3)).</p>
<p>In addition to one of the symbols above, the <i>flags</i> parameter may also, optionally, be bitwise or'd with <b>GD_SEEK_WRITE</b>, which will result in the field being padded (with zero for integer types, or a IEEE-754 conforming not-a-number otherwise) in the event of seeking past the end-of-field marker.</p>
<p>The effect of attempting to seek past the end-of-field is encoding specific. Some encodings don't actually add the padding requested by <b>GD_SEEK_WRITE</b> unless a subsequent <b>gd_putdata</b>(3) call is used to add more data to the field at the new end-of-field. Other encodings add the padding, advancing the end-of-field, regardless of subsequent writes. Similarly, attempting to seek past the end-of-field marker in read mode (without specifying <b>GD_SEEK_WRITE</b>) is also encoding specific: in some encodings the field pointer will be moved past the end-of-field marker, while in others, it will be repositioned to the end of field. Check the return value to determine the result.</p>
<p>In general, <b>GD_SEEK_WRITE</b> should be used on <b>gd_seek</b>() calls before a write via <b>gd_putdata</b>(3), while calls before a read via <b>gd_getdata</b>(3) should omit the <b>GD_SEEK_WRITE</b> flag. So the following:</p>
<dl> 
 
<dd><b>gd_seek(</b><i>dirfile</i><b>, </b><i>field_code</i><b>, </b><i>a</i><b>, </b><i>b</i><b>,</b> <b>GD_SEEK_SET | GD_SEEK_WRITE);</b> <br/> <b>gd_putdata(</b><i>dirfile</i><b>, </b><i>field_code</i><b>, GD_HERE, 0, </b><i>c</i><b>, </b><i>d</i><b>, </b><i>type</i><b>,</b> <i>data</i><b>);</b></dd>
</dl>
<p>is equivalent to:</p>
<dl> 
 
<dd><b>gd_putdata(</b><i>dirfile</i><b>, </b><i>field_code</i><b>, </b><i>a</i><b>, </b><i>b</i><b>, </b><i>c</i><b>, </b><i>d</i><b>,</b> <i>type</i><b>, </b><i>data</i><b>);</b></dd>
</dl>
<p>and, similarly,</p>
<dl> 
 
<dd><b>gd_seek(</b><i>dirfile</i><b>, </b><i>field_code</i><b>, </b><i>a</i><b>, </b><i>b</i><b>, GD_SEEK_SET);</b> <br/> <b>gd_getdata(</b><i>dirfile</i><b>, </b><i>field_code</i><b>, GD_HERE, 0, </b><i>c</i><b>, </b><i>d</i><b>, </b><i>type</i><b>,</b> <i>data</i><b>);</b></dd>
</dl>
<p>is equivalent to:</p>
<dl> 
 
<dd><b>gd_getdata(</b><i>dirfile</i><b>, </b><i>field_code</i><b>, </b><i>a</i><b>, </b><i>b</i><b>, </b><i>c</i><b>, </b><i>d</i><b>,</b> <i>type</i><b>, </b><i>data</i><b>);</b></dd>
</dl>
<p>Only <b>RAW</b> fields (and the implicit <i>INDEX</i> field) have field I/O pointers associated with them. Calling <b>gd_seek</b>() on a derived field will move the field pointers of all of the field's inputs. It is possible to create derived fields which simultaneously read from different places of the same input field. Calling <b>gd_seek</b>() on such a field will result in an error.</p>
 <h2>RETURN VALUE</h2>
<p>Upon successful completion, <b>gd_seek</b>() returns a non-negative integer indicating the I/O position, in samples, of the specified field after performing the seek. On error, it returns a negative-valued error code. Possible error codes are:</p>
<dl> 
<dt><b>GD_E_ALLOC</b></dt> 
<dd>The library was unable to allocate memory.</dd> 
<dt><b>GD_E_ARGUMENT</b></dt> 
<dd>The <i>flags</i> parameter didn't contain exactly one of <b>GD_SEEK_SET</b>, <b>GD_SEEK_CUR</b>, or <b>GD_SEEK_END</b>.</dd> 
<dt><b>GD_E_BAD_CODE</b></dt> 
<dd>The field specified by <i>field_code</i>, or one of the fields it uses for input, was not found in the database.</dd> 
<dt><b>GD_E_BAD_DIRFILE</b></dt> 
<dd>The supplied dirfile was invalid.</dd> 
<dt><b>GD_E_BAD_FIELD_TYPE</b></dt> 
<dd>An attempt was made to seek relative to <b>GD_SEEK_END</b> on the <i>INDEX</i> field, which has no end-of-field marker.</dd> 
<dt><b>GD_E_DIMENSION</b></dt> 
<dd>The specified field or one of its inputs wasn't of vector type.</dd> 
<dt><b>GD_E_DOMAIN</b></dt> 
<dd>The field position couldn't be set due to a derived field reading simultaneously from more than one place in a <b>RAW</b> field.</dd> 
<dt><b>GD_E_INTERNAL_ERROR</b></dt> 
<dd>An internal error occurred in the library while trying to perform the task. This indicates a bug in the library. Please report the incident to the maintainer.</dd> 
<dt><b>GD_E_IO</b></dt> 
<dd>An error occurred while trying to open or read from a file on disk containing a raw field.</dd> 
<dt><b>GD_E_RANGE</b></dt> 
<dd>The request resulted an attempt to move the I/O pointer of the specified field or one of its inputs to a negative sample number.</dd> 
<dt><b>GD_E_RECURSE_LEVEL</b></dt> 
<dd>Too many levels of recursion were encountered while trying to resolve <i>field_code</i>. This usually indicates a circular dependency in field specification in the dirfile.</dd> 
<dt><b>GD_E_UNKNOWN_ENCODING</b></dt> 
<dd>The encoding scheme of a RAW field could not be determined. This may also indicate that the binary file associated with the RAW field could not be found.</dd> 
<dt><b>GD_E_UNSUPPORTED</b></dt> 
<dd>Reading from dirfiles with the encoding scheme of the specified dirfile is not supported by the library. See <a href="/docs/linux/man/5-dirfile-encoding/">dirfile-encoding</a>(5) for details on dirfile encoding schemes.</dd>
</dl>
<p>The error code is also stored in the <b>DIRFILE</b> object and may be retrieved after this function returns by calling <b>gd_error</b>(3). A descriptive error string for the error may be obtained by calling <b>gd_error_string</b>(3).</p>
 <h2>HISTORY</h2>
<p>The <b>gd_seek</b>() function appeared in GetData-0.8.0.</p>
<p>In GetData-0.10.0, the error return from this function changed from -1 to a negative-valued error code.</p>
 <h2>SEE ALSO</h2>
<p><b>gd_getdata</b>(3), <b>gd_open</b>(3), <b>gd_putdata</b>(3), <b>gd_tell</b>(3)</p>

---
title: "gd_tell(3)"
name: "gd_tell"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_tell/"
description: "gd_tell – report the position of a Dirfile field I/O pointer"
---

<p>gd_tell – report the position of a Dirfile field I/O pointer</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
off_t gd_tell(DIRFILE *dirfile, const char *field_code);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_tell</b>() function reports the current position of the I/O pointer of the field <i>field_code</i> in the <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5) database specified by <i>dirfile</i>.</p>
<p>Only <b>RAW</b> fields (and the implicit <i>INDEX</i> field) have field pointers associated with them. Calling <b>gd_tell</b>() on a derived field will report the position of the I/O pointer of the derived field only if all of it's inputs are positioned the same. Otherwise, an error results.</p>
 <h2>RETURN VALUE</h2>
<p>Upon successful completion, <b>gd_tell</b>() returns a non-negative integer indicating the I/O position of the specified field in samples. On error, it returns a negative-valued error code. Possible error codes are:</p>
<dl> 
<dt><b>GD_E_ALLOC</b></dt> 
<dd>The library was unable to allocate memory.</dd> 
<dt><b>GD_E_BAD_CODE</b></dt> 
<dd>The field specified by <i>field_code</i>, or one of the fields it uses for input, was not found in the database.</dd> 
<dt><b>GD_E_BAD_DIRFILE</b></dt> 
<dd>The supplied dirfile was invalid.</dd> 
<dt><b>GD_E_DIMENSION</b></dt> 
<dd>The specified field or one of its inputs wasn't of vector type.</dd> 
<dt><b>GD_E_DOMAIN</b></dt> 
<dd>The I/O position of a derived field wasn't well defined because its input fields simultaneously read from different places in the same <b>RAW</b> field.</dd> 
<dt><b>GD_E_INTERNAL_ERROR</b></dt> 
<dd>An internal error occurred in the library while trying to perform the task. This indicates a bug in the library. Please report the incident to the maintainer.</dd> 
<dt><b>GD_E_IO</b></dt> 
<dd>An error occurred while trying to open or read from a file on disk containing a raw field.</dd> 
<dt><b>GD_E_RECURSE_LEVEL</b></dt> 
<dd>Too many levels of recursion were encountered while trying to resolve <i>field_code</i>. This usually indicates a circular dependency in field specification in the dirfile.</dd> 
<dt><b>GD_E_UNKNOWN_ENCODING</b></dt> 
<dd>The encoding scheme of a RAW field could not be determined. This may also indicate that the binary file associated with the RAW field could not be found.</dd> 
<dt><b>GD_E_UNSUPPORTED</b></dt> 
<dd>Reading from dirfiles with the encoding scheme of the specified dirfile is not supported by the library. See <a href="/docs/linux/man/5-dirfile-encoding/">dirfile-encoding</a>(5) for details on dirfile encoding schemes.</dd>
</dl>
<p>The error code is also stored in the <b>DIRFILE</b> object and may be retrieved after this function returns by calling <b>gd_error</b>(3). A descriptive error string for the error may be obtained by calling <b>gd_error_string</b>(3).</p>
 <h2>HISTORY</h2>
<p>The <b>gd_tell</b>() function appeared in GetData-0.8.0.</p>
<p>In GetData-0.10.0, the error return from this function changed from -1 to a negative-valued error code.</p>
 <h2>SEE ALSO</h2>
<p><b>gd_getdata</b>(3), <b>gd_open</b>(3), <b>gd_putdata</b>(3), <b>gd_seek</b>(3).</p>

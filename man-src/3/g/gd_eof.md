---
title: "gd_eof(3)"
name: "gd_eof"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_eof/"
description: "gd_eof – find the end of a Dirfile field"
---

<p>gd_eof – find the end of a Dirfile field</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
off_t gd_eof(DIRFILE *dirfile, const char *field_code);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_eof</b>() function queries a <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5) database specified by <i>dirfile</i> and determines the sample number of the end-of-field marker for the vector field given by <i>field_code</i>. This is effectively the total number of samples available for the field, including any frame offset.</p>
<p>The caller should not assume that this is equivalent (when accounting for the samples-per-frame of the indicated field) to the number of frames in the database returned by <b>gd_nframes</b>(3), nor even that the end-of-field marker falls on a frame boundary.</p>
<p>For a <b>RAW</b> field, the end-of-field marker occurs immediately after the last datum in the data file associated with the field. The special field <i>INDEX</i> has no end-of-field marker.</p>
<p>The end-of-field of a <b>PHASE</b> field is the end-of-field of its input adjusted by the <b>PHASE</b> field's shift. For other vector field types, the end-of-field marker is the smallest end-of-field marker of any of its inputs.</p>
<p>If the end-of-field marker for a field is less than or equal to its beginning-of-field marker (see <b>gd_bof</b>(3)), then that field has no data. For a <b>RAW</b> field, the difference between the beginning- and end-of-field markers indicates the number of samples of data actually stored on disk.</p>
<p>The <i>dirfile</i> argument must point to a valid DIRFILE object previously created by a call to <b>gd_open</b>(3).</p>
 <h2>RETURN VALUE</h2>
<p>Upon successful completion, <b>gd_eof</b>() returns the sample number of the end-of-field marker for the indicated field, which is never negative. On error, it returns a negative-valued error code. Possible error codes are:</p>
<dl> 
<dt><b>GD_E_ALLOC</b></dt> 
<dd>The library was unable to allocate memory.</dd> 
<dt><b>GD_E_BAD_CODE</b></dt> 
<dd>The field specified by <i>field_code</i> or one of the fields it uses as input was not found in the database.</dd> 
<dt><b>GD_E_BAD_DIRFILE</b></dt> 
<dd>The supplied dirfile was invalid.</dd> 
<dt><b>GD_E_BAD_FIELD_TYPE</b></dt> 
<dd>The location of the non-existent end-of-field marker for the special field <i>INDEX</i> was requested, possibly as a result of the field specified by <i>field_code</i> using <i>INDEX</i> as one of its inputs.</dd> 
<dt><b>GD_E_DIMENSION</b></dt> 
<dd>A scalar field was found where a vector field was expected in the definition of <i>field_code</i> or one of its inputs, or else <i>field_code</i> itself specified a scalar field.</dd> 
<dt><b>GD_E_INTERNAL_ERROR</b></dt> 
<dd>An internal error occurred in the library while trying to perform the task. This indicates a bug in the library. Please report the incident to the GetData developers.</dd> 
<dt><b>GD_E_IO</b></dt> 
<dd>An I/O error occurred while deterimining the size of the raw data file associated with the field, or one of its input fields.</dd> 
<dt><b>GD_E_RECURSE_LEVEL</b></dt> 
<dd>Too many levels of recursion were encountered while trying to resolve <i>field_code</i>. This usually indicates a circular dependency in field specification in the dirfile.</dd> 
<dt><b>GD_E_UNKNOWN_ENCODING</b></dt> 
<dd>The size of the decoded data file associated with the specified field or one of its inputs could not be determined, because its encoding scheme was not understood.</dd> 
<dt><b>GD_E_UNSUPPORTED</b></dt> 
<dd>The size of the decoded data file associated with the specified field or one of its inputs could not be determined, because its encoding scheme was not supported.</dd>
</dl>
<p>The error code is also stored in the <b>DIRFILE</b> object and may be retrieved after this function returns by calling <b>gd_error</b>(3). A descriptive error string for the error may be obtained by calling <b>gd_error_string</b>(3).</p>
 <h2>HISTORY</h2>
<p>The <b>gd_eof</b>() function appeared in GetData-0.7.0.</p>
<p>In GetData-0.10.0, the error return from this function changed from -1 to a negative-valued error code.</p>
 <h2>SEE ALSO</h2>
<p><b>gd_bof</b>(3), <b>gd_error</b>(3), <b>gd_error_string</b>(3), <b>gd_nframes</b>(3), <b>gd_open</b>(3), <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5), <a href="/docs/linux/man/5-dirfile-encoding/">dirfile-encoding</a>(5)</p>

---
title: "gd_bof(3)"
name: "gd_bof"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_bof/"
description: "gd_bof – find the start of data in a Dirfile field"
---

<p>gd_bof – find the start of data in a Dirfile field</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
off_t gd_bof(DIRFILE *dirfile, const char *field_code);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_bof</b>() function queries a <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5) database specified by <i>dirfile</i> and finds the beginning-of-field marker for the vector field given by <i>field_code</i>.</p>
<p>The caller should not assume that the beginning-of-field marker falls on a frame boundary. The beginning-of-field marker is never negative.</p>
<p>For a <b>RAW</b> field, the beginning-of-field corresponds to the frame offset of that field (see <b>gd_frameoffset</b>(3)). The beginning-of-field marker of the special field <i>INDEX</i> is zero.</p>
<p>The beginning-of-field of a <b>PHASE</b> field is the beginning-of-field of its input adjusted by the <b>PHASE</b> field's shift (or zero, if the shift would make it negative). The beginning-of-field for all other vector fields is the the latest beginning-of-field of any of its input fields.</p>
<p>If the beginning-of-field marker of a field is greather than or equal to its end-of-field marker (see <b>gd_eof</b>(3)), then that field contains no data. For a <b>RAW</b> field, the difference between the locations of the beginning- and end-of-field markers indicates the number of samples of data actually stored on disk.</p>
<p>The <i>dirfile</i> argument must point to a valid DIRFILE object previously created by a call to <b>gd_open</b>(3).</p>
 <h2>RETURN VALUE</h2>
<p>Upon successful completion, <b>gd_bof</b>() returns a non-negative integer which is the sample number of the beginning-of-field marker for the specified field. On error, it returns a negative-valued error code. Possible error codes are:</p>
<dl> 
<dt><b>GD_E_BAD_CODE</b></dt> 
<dd>The field specified by <i>field_code</i> or one of the fields it uses as input was not found in the database.</dd> 
<dt><b>GD_E_BAD_DIRFILE</b></dt> 
<dd>The supplied dirfile was invalid.</dd> 
<dt><b>GD_E_DIMENSION</b></dt> 
<dd>A scalar field was found where a vector field was expected in the definition of <i>field_code</i> or one of its inputs, or else <i>field_code</i> itself specified a scalar field.</dd> 
<dt><b>GD_E_INTERNAL_ERROR</b></dt> 
<dd>An internal error occurred in the library while trying to perform the task. This indicates a bug in the library. Please report the incident to the GetData developers.</dd> 
<dt><b>GD_E_RECURSE_LEVEL</b></dt> 
<dd>Too many levels of recursion were encountered while trying to resolve <i>field_code</i>. This usually indicates a circular dependency in field specification in the dirfile.</dd>
</dl>
<p>The error code is also stored in the <b>DIRFILE</b> object and may be retrieved after this function returns by calling <b>gd_error</b>(3). A descriptive error string for the error may be obtained by calling <b>gd_error_string</b>(3).</p>
 <h2>HISTORY</h2>
<p>The <b>gd_bof</b>() function appeared in GetData-0.7.0.</p>
<p>Before GetData-0.10.0, this function could also fail with the error code <b>GD_E_ALLOC</b>.</p>
<p>In GetData-0.10.0, the error return from this function changed from -1 to a negative-valued error code.</p>
 <h2>SEE ALSO</h2>
<p><b>gd_eof</b>(3), <b>gd_error</b>(3), <b>gd_error_string</b>(3), <b>gd_frameoffset</b>(3), <b>gd_open</b>(3), <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5), <a href="/docs/linux/man/5-dirfile-encoding/">dirfile-encoding</a>(5)</p>

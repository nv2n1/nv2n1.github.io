---
title: "gd_nframes(3)"
name: "gd_nframes"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_nframes/"
description: "gd_nframes – report the size of a Dirfile"
---

<p>gd_nframes – report the size of a Dirfile</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
off_t gd_nframes(DIRFILE *dirfile);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_nframes</b>() function queries a <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5) database specified by <i>dirfile</i> and returns the number of frames in the database. Since different fields may have differing number of frames, the Dirfile Standards (see <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5)) dictate that the number of frames in the database is defined to be equal to the number of frames in the reference field defined by the <b>/REFERENCE</b> directive (see <a href="/docs/linux/man/5-dirfile-format/">dirfile-format</a>(5)) or, if no such reference field is defined, by the first raw field specified in the format specification.</p>
<p>If no vector fields are defined in the database, <b>gd_nframes</b>() returns zero and succeeds.</p>
<p>The <i>dirfile</i> argument must point to a valid DIRFILE object previously created by a call to <b>gd_open</b>(3).</p>
 <h2>RETURN VALUE</h2>
<p>Upon successful completion, <b>gd_nframes</b>() returns the number of frames in the dirfile, which is never negative. On error, it returns a negative-valued error code. Possible error codes are:</p>
<dl> 
<dt><b>GD_E_ALLOC</b></dt> 
<dd>The library was unable to allocate memory.</dd> 
<dt><b>GD_E_BAD_DIRFILE</b></dt> 
<dd>The supplied dirfile was invalid.</dd> 
<dt><b>GD_E_IO</b></dt> 
<dd>An I/O error occurred while determining the number of samples in the data file associated with the reference field.</dd> 
<dt><b>GD_E_UNKNOWN_ENCODING</b></dt> 
<dd>The number of samples available for the reference field could not be determined because the encoding used to store the reference field's data file was not understood.</dd> 
<dt><b>GD_E_UNSUPPORTED</b></dt> 
<dd>GetData does not support determining the number of samples for the encoding of of the data file associated with the reference field.</dd>
</dl>
<p>The error code is also stored in the <b>DIRFILE</b> object and may be retrieved after this function returns by calling <b>gd_error</b>(3). A descriptive error string for the error may be obtained by calling <b>gd_error_string</b>(3).</p>
 <h2>HISTORY</h2>
<p>The <b>get_nframes</b>() function appeared in GetData-0.3.0.</p>
<p>In GeData-0.7.0, this function was renamed to <b>gd_nframes</b>().</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-dirfile/">dirfile</a>(5), <a href="/docs/linux/man/5-dirfile-encoding/">dirfile-encoding</a>(5), <b>gd_open</b>(3), <b>gd_bof</b>(3), <b>gd_eof</b>(3), <b>gd_error</b>(3), <b>gd_error_string</b>(3)</p>

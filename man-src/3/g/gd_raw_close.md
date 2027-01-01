---
title: "gd_raw_close(3)"
name: "gd_raw_close"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_raw_close/"
description: "gd_flush gd_raw_close gd_sync – write all pending Dirfile changes to disk or close open raw fields"
---

<p>gd_flush gd_raw_close gd_sync – write all pending Dirfile changes to disk or close open raw fields</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
int gd_flush(DIRFILE *dirfile, const char *field_code);
int gd_raw_close(DIRFILE *dirfile, const char *field_code);
int gd_sync(DIRFILE *dirfile, const char *field_code);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_sync</b>() function flushes all pending writes to disk of raw data files associated with <i>field_code</i>, or its input(s), in the dirfile specified by <i>dirfile</i>. If the <i>field_code</i> contains a valid representation suffix, it will be ignored.</p>
<p>As a special case, if NULL is passed to <b>gd_sync</b>() as <i>field_code</i>, all fields in <i>dirfile</i> will be flushed. In this special case, modified metadata will also be flushed to disk as if <b>gd_metaflush</b>(3) had been called. If the dirfile has been opened read-only, this function does nothing. Additionally, some encoding schemes may implement this as a NOP.</p>
<p>The <b>gd_raw_close</b>() function closes any raw data files which GetData has opened associated with <i>field_code</i>, or its input(s). Again, if <i>field_code</i> is NULL, all open data files are closed. The I/O pointer of any <b>RAW</b> field which is closed is reset to the beginning-of-field.</p>
<p>Calling <b>gd_flush</b>() is essentially equivalent to calling first <b>gd_sync</b>() and then <b>gd_raw_close</b>() (ie. it does both tasks), although, if <i>field_code</i> is NULL, the order of operations if may be different than making the two explicit calls.</p>
 <h2>RETURN VALUE</h2>
<p>On success, these functions return zero. On error, a negative-valued error code is returned. Possible error codes are:</p>
<dl> 
<dt><b>GD_E_ALLOC</b></dt> 
<dd>The library was unable to allocate memory.</dd> 
<dt><b>GD_E_BAD_CODE</b></dt> 
<dd>The field specified by <i>field_code</i> was not found in the database.</dd> 
<dt><b>GD_E_BAD_DIRFILE</b></dt> 
<dd>The supplied dirfile was invalid.</dd> 
<dt><b>GD_E_IO</b></dt> 
<dd>An I/O error occurred while trying to write modified data or metadata to disk.</dd> 
<dt><b>GD_E_LINE_TOO_LONG</b></dt> 
<dd>While attempting to flush modified metadata to disk, a field specification line exceeded the maximum allowed length. On most platforms, the maximum length is at least 2**31 bytes, so this typically indicates something pathological happening.</dd> 
<dt><b>GD_E_RECURSE_LEVEL</b></dt> 
<dd>Too many levels of recursion were encountered while trying to resolve <i>field_code</i>. This usually indicates a circular dependency in field specification in the dirfile.</dd>
</dl>
<p>The error code is also stored in the <b>DIRFILE</b> object and may be retrieved after this function returns by calling <b>gd_error</b>(3). A descriptive error string for the error may be obtained by calling <b>gd_error_string</b>(3).</p>
 <h2>HISTORY</h2>
<p>The <b>dirfile_flush</b>() function appeared in GetData-0.3.0.</p>
<p>In GetData-0.7.0, this function was renamed to <b>gd_flush</b>().</p>
<p>The <b>gd_raw_close</b>() and <b>gd_sync</b>() functions appeared in GetData-0.8.0.</p>
<p>In GetData-0.10.0, the error return from these functions changed from -1 to a negative-valued error code.</p>
 <h2>SEE ALSO</h2>
<p><b>gd_close</b>(3), <b>gd_dirfile_standards</b>(3), <b>gd_error</b>(3), <b>gd_error_string</b>(3), <b>gd_metaflush</b>(3), <b>gd_open</b>(3)</p>

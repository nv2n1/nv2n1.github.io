---
title: "gd_discard(3)"
name: "gd_discard"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_discard/"
description: "gd_close, gd_discard – close a Dirfile and free associated memory"
---

<p>gd_close, gd_discard – close a Dirfile and free associated memory</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
int gd_close(DIRFILE *dirfile);
int gd_discard(DIRFILE *dirfile);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_close</b>() and <b>gd_discard</b>() attempt to close the open Dirfile <i>dirfile</i> and free all memory associated with it.</p>
<p>The <b>gd_close</b>() function first flushes all pending metadata updates to disk. This step is skipped by <b>gd_discard</b>(), which simply discards metadata changes. For dirfiles opened read-only, these two functions are equivalent.</p>
<p>Next, all pending data is flushed to disk and all open data files closed. In order to ensure that modified data files associated with <b>RAW</b> fields are properly terminated, changes to <b>RAW</b> data files are still flushed to disk by <b>gd_discard</b>().</p>
<p>Finally, if the above didn't encounter an error, these functions free memory associated with the DIRFILE object.</p>
<p>If <i>dirfile</i> is NULL, nothing happens, and the call succeeds.</p>
<p>One of these functions should be called on all pointers returned by <b>gd_cbopen</b>(3), <b>gd_open</b>(3), and <b>gd_invalid_dirfile</b>(3), even if the call to those function failed. After <b>gd_close</b>() or <b>gd_discard</b>() returns successfully, the pointer <i>dirfile</i> should be considered invalid.</p>
<p>Metadata is written to disk using the current Standards Version as stored in the <i>dirfile</i> object. See <b>gd_dirfile_standards</b>(3) to change or report the current Standards Version. If the dirfile metadata conforms to no known Standards Version, Standards non-compliant metadata will be written.</p>
 <h2>RETURN VALUE</h2>
<p><b>gd_close</b>() and <b>gd_discard</b>() return zero on success. On error, they do not de-allocate <i>dirfile</i> and instead return a negative-valued error code. Possible error codes are:</p>
<dl> 
<dt><b>GD_E_ALLOC</b></dt> 
<dd>The library was unable to allocate memory.</dd> 
<dt><b>GD_E_LINE_TOO_LONG</b></dt> 
<dd>While attempting to flush modified metadata to disk, a field specification line exceeded the maximum allowed length. On most platforms, the maximum length is at least 2**31 bytes, so this typically indicates something pathological happening.</dd> 
<dt><b>GD_E_IO</b></dt> 
<dd>An I/O error occurred while trying to write modified data or metadata to disk. In this case, another call to <b>gd_close</b>() or <b>gd_discard</b>() may be attempted.</dd>
</dl>
<p>The error code is also stored in the <b>DIRFILE</b> object and may be retrieved after this function returns by calling <b>gd_error</b>(3). A descriptive error string for the error may be obtained by calling <b>gd_error_string</b>(3).</p>
 <h2>HISTORY</h2>
<p>The function <b>dirfile_close</b>() appeared in GetData-0.3.0.</p>
<p>The function <b>dirfile_discard</b>() appeared in GetData-0.6.0.</p>
<p>In GetData-0.7.0 these functions were renamed to <b>gd_close</b>() and <b>gd_discard</b>().</p>
<p>In GetData-0.10.0, the error return from these functions changed from -1 to a negative-valued error code.</p>
 <h2>SEE ALSO</h2>
<p><b>gd_dirfile_standards</b>(3), <b>gd_error</b>(3), <b>gd_error_string</b>(3), <b>gd_flush</b>(3), <b>gd_invalid_dirfile</b>(3), <b>gd_open</b>(3)</p>

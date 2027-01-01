---
title: "gd_metaflush(3)"
name: "gd_metaflush"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_metaflush/"
description: "gd_metaflush – write modified Dirfile metadata to disk"
---

<p>gd_metaflush – write modified Dirfile metadata to disk</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
int gd_metaflush(DIRFILE *dirfile);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_metaflush</b>() function flushes all pending metadata changes in the dirfile specified by <i>dirfile</i> to disk. This is accomplished by re-writing the format specification fragments containing modified metadata, overwriting the existing files. Format file fragments which are unchanged are not touched.</p>
<p>Metadata is written to disk using the current Standards Version as stored in the <i>dirfile</i> object. See <b>gd_dirfile_standards</b>(3) to change or report the current Standards Version. If the dirfile metadata conforms to no known Standards Version, a Standards non-compliant fragment will be written.</p>
<p>This function flushes only metadata. To flush the field data as well, call <b>gd_sync</b>(3) instead.</p>
 <h2>RETURN VALUE</h2>
<p>On success, zero is returned. On error, a negative-valued error code is returned. Possible error codes are:</p>
<dl> 
<dt><b>GD_E_ACCMODE</b></dt> 
<dd>The supplied dirfile was opened in read-only mode.</dd> 
<dt><b>GD_E_ALLOC</b></dt> 
<dd>The library was unable to allocate memory.</dd> 
<dt><b>GD_E_BAD_DIRFILE</b></dt> 
<dd>The supplied dirfile was invalid.</dd> 
<dt><b>GD_E_IO</b></dt> 
<dd>An I/O error occurred while trying to write modified metadata to disk.</dd> 
<dt><b>GD_E_LINE_TOO_LONG</b></dt> 
<dd>While attempting to flush modified metadata to disk, a field specification line exceeded the maximum allowed length. On most platforms, the maximum length is at least 2**31 bytes, so this typically indicates something pathological happening.</dd>
</dl>
<p>The error code is also stored in the <b>DIRFILE</b> object and may be retrieved after this function returns by calling <b>gd_error</b>(3). A descriptive error string for the error may be obtained by calling <b>gd_error_string</b>(3).</p>
 <h2>NOTES</h2>
<p>When writing metadata using Standards Version 4 or earlier, the reference field may change, owing to the lack of a <b>/REFERENCE</b> directive. A work-around is to upgrade to Standards Version 5 or later.</p>
 <h2>HISTORY</h2>
<p>The <b>dirfile_metaflush</b>() function appeared in GetData-0.4.0.</p>
<p>In GetData-0.7.0, this function was renamed to <b>gd_metaflush</b>().</p>
<p>in GetData-0.10.0, the error return from this function changed from -1 to a negative-valued error code.</p>
 <h2>SEE ALSO</h2>
<p><b>gd_close</b>(3), <b>gd_dirfile_standards</b>(3), <b>gd_error</b>(3), <b>gd_error_string</b>(3), <b>gd_open</b>(3), <b>gd_rewrite_fragment</b>(3), <b>gd_sync</b>(3)</p>

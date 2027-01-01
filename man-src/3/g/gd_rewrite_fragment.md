---
title: "gd_rewrite_fragment(3)"
name: "gd_rewrite_fragment"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_rewrite_fragment/"
description: "gd_rewrite_fragment – re-write a Dirfile format specification fragment"
---

<p>gd_rewrite_fragment – re-write a Dirfile format specification fragment</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
int gd_rewrite_fragment(DIRFILE *dirfile, int fragment);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_rewrite_fragment</b>() writes the format specification fragment specified by <i>fragment</i> to disk, regardless of whether it has changed or not, overwriting the existing file.</p>
<p>In addition to being simply a valid fragment index, <i>fragment</i> may also be the special value <b>GD_ALL_FRAGMENTS</b>, which indicates that all fragments should be rewritten.</p>
<p>Metadata is written to disk using the current Standards Version as stored in the <i>dirfile</i> object. See <b>gd_dirfile_standards</b>(3) to change or report the current Standards Version. If the dirfile metadata conforms to no known Standards Version, a Standards non-compliant fragment will be written.</p>
 <h2>RETURN VALUE</h2>
<p>On success, zero is returned. On error, a negative-valued error code is returned. Possible error codes are:</p>
<dl> 
<dt><b>GD_E_ACCMODE</b></dt> 
<dd>The supplied dirfile was opened in read-only mode.</dd> 
<dt><b>GD_E_ALLOC</b></dt> 
<dd>The library was unable to allocate memory.</dd> 
<dt><b>GD_E_BAD_DIRFILE</b></dt> 
<dd>The supplied dirfile was invalid.</dd> 
<dt><b>GD_E_BAD_INDEX</b></dt> 
<dd>The supplied fragment index was out of range.</dd> 
<dt><b>GD_E_IO</b></dt> 
<dd>An I/O error occurred while trying to write modified metadata to disk.</dd> 
<dt><b>GD_E_LINE_TOO_LONG</b></dt> 
<dd>While attempting to flush modified metadata to disk, a field specification line exceeded the maximum allowed length. On most platforms, the maximum length is at least 2**31 bytes, so this typically indicates something pathological happening.</dd>
</dl>
<p>The error code is also stored in the <b>DIRFILE</b> object and may be retrieved after this function returns by calling <b>gd_error</b>(3). A descriptive error string for the error may be obtained by calling <b>gd_error_string</b>(3).</p>
 <h2>BUGS</h2>
<p>When writing metadata using Standards Version 4 or earlier, the reference field may change, owing to the lack of a <b>/REFERENCE</b> directive. A work-around is to upgrade to Standards Version 5 or later.</p>
 <h2>HISTORY</h2>
<p>The <b>gd_rewrite_fragment</b>() function appeared in GetData-0.7.0.</p>
<p>In GetData-0.10.0, the error return from this function changed from -1 to a negative-valued error code.</p>
 <h2>SEE ALSO</h2>
<p><b>gd_close</b>(3), <b>gd_dirfile_standards</b>(3), <b>gd_error</b>(3), <b>gd_error_string</b>(3), <b>gd_flush</b>(3), <b>gd_metaflush</b>(3), <b>gd_open</b>(3)</p>

---
title: "gd_uninclude(3)"
name: "gd_uninclude"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_uninclude/"
description: "gd_uninclude – remove a format specification fragment from a Dirfile"
---

<p>gd_uninclude – remove a format specification fragment from a Dirfile</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
int gd_uninclude(DIRFILE *dirfile, int fragment_index, int del);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_uninclude</b>() removes the format specification fragment indexed by <i>fragment_index</i> from the specified dirfile, as well as any fragments the indicated fragment INCLUDEs. Fields defined in the removed fragments will be removed from the dirfile.</p>
<p>Before removing the specified fragment, all pending writes are flushed to <b>RAW</b> fields defined the the removed fragments. If <i>del</i> is zero, metadata changes will also be written to the removed fragments. If <i>del</i> is non-zero, the format specification fragments will be deleted from disk, if possible. Regardless of the value of <i>del</i>, binary data files associated with <b>RAW</b> fields defined in the removed fragments will not be deleted. To delete these binary files, use <b>gd_delete</b>(3) before calling this function.</p>
<p>The primary format specification (the fragment indexed by zero) cannot be removed from the dirfile.</p>
 <h2>RETURN VALUE</h2>
<p>On success, <b>gd_uninclude</b>() returns zero. On error, a negative-valued error code is returned. Possible error codes are:</p>
<dl> 
<dt><b>GD_E_ACCMODE</b></dt> 
<dd>The supplied dirfile was opened in read-only mode.</dd> 
<dt><b>GD_E_ALLOC</b></dt> 
<dd>The library was unable to allocate memory.</dd> 
<dt><b>GD_E_BAD_DIRFILE</b></dt> 
<dd>The supplied dirfile was invalid.</dd> 
<dt><b>GD_E_BAD_INDEX</b></dt> 
<dd>The supplied fragment index was out of range, or an attempt was made to remove the primary format specification.</dd> 
<dt><b>GD_E_IO</b></dt> 
<dd>An I/O error occurred while trying to write modified data or metadata to disk.</dd> 
<dt><b>GD_E_PROTECTED</b></dt> 
<dd>The metadata of the fragment which included the removed fragment was protected from change.</dd>
</dl>
<p>The error code is also stored in the <b>DIRFILE</b> object and may be retrieved after this function returns by calling <b>gd_error</b>(3). A descriptive error string for the error may be obtained by calling <b>gd_error_string</b>(3).</p>
 <h2>NOTES</h2>
<p>This function re-arranges the remaining format specification fragments in some unspecified way, except for the primary fragment, which is guaranteed to remain at index zero. Callers which cache format specification fragment indices must re-initialise their cache after calling this function.</p>
 <h2>HISTORY</h2>
<p>The <b>dirfile_uninclude</b>() function appeared in GetData-0.5.0.</p>
<p>In GetData-0.7.0, this function was renamed to <b>gd_uninclude</b>().</p>
<p>In GetData-0.10.0, the error return from this function changed from -1 to a negative-valued error code.</p>
 <h2>SEE ALSO</h2>
<p><b>gd_delete</b>(3), <b>gd_include</b>(3), <b>gd_open</b>(3), <b>gd_error</b>(3), <b>gd_error_string</b>(3), <b>gd_fragmentname</b>(3), <b>gd_nfragments</b>(3), <b>gd_reference</b>(3), <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5), <a href="/docs/linux/man/5-dirfile-encoding/">dirfile-encoding</a>(5), <a href="/docs/linux/man/5-dirfile-format/">dirfile-format</a>(5)</p>

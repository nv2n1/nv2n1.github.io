---
title: "gd_desync(3)"
name: "gd_desync"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_desync/"
description: "gd_desync – check for a change of metadata on disk"
---

<p>gd_desync – check for a change of metadata on disk</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
int gd_desync(DIRFILE *dirfile, unsigned int flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_desync</b>() function determines whether the metadata of the loaded <i>dirfile</i> has become desynchronised from the format specification fragments on disk, due to a third party modifying the Dirfile metadata on disk after GetData opened it. If <i>dirfile</i> has become desynchronised, this function can, optionally, reload the dirfile.</p>
<p>The <i>flags</i> argument influences how the function works. It should be zero or more of the following flags, bitwise or'd together:</p>
<dl> 
<dt><b>GD_DESYNC_PATHCHECK</b></dt> 
<dd>Ignore GetData's internal directory cache, and use the format fragments' full path when checking for modifications. This flag is of particular importance when the <i>dirfilename</i> passed to <b>gd_cbopen</b>(3), or directory paths used in included fragments, contain symbolic links: with this flag, these symbolic links will be re-evaluated. Without it, the target of the symbolic links in effect when the dirfile was first opened will be considered instead.</dd> 
<dt><b>GD_DESYNC_REOPEN</b></dt> 
<dd>If this flag is specified, and <b>gd_desync</b>() detects desynchronisation, the Dirfile will be re-opened in place using the exiting <i>dirfile</i> pointer. In this case, upon a positive result from this function, the caller must discard all cached information about the dirfile, even the assumption that <i>dirfile</i> has been successfully opened. <p>Re-opening the dirfile is equivalent to calling <b>gd_discard</b>(3), and then <b>gd_cbopen</b>(3) with the same arguments used when originally creating <i>dirfile</i>, except that the <i>dirfile</i> pointer doesn't change its value. As a result, this function may invoke the registered parser callback function (see <b>gd_cbopen</b>(3) and <b>gd_parser_callback</b>(3)).</p>  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>When successful, this function returns zero if the loaded dirfile has not desynchronised, or one if it has. On error, a negative-valued error code is returned, regardless of desynchronisation. Possible error codes are:</p>
<dl> 
<dt><b>GD_E_ALLOC</b></dt> 
<dd>The library was unable to allocate memory.</dd> 
<dt><b>GD_E_BAD_DIRFILE</b></dt> 
<dd>The supplied dirfile was invalid.</dd> 
<dt><b>GD_E_IO</b></dt> 
<dd>An error occurred while trying to obtain the modification time of a fragment.</dd>
</dl>
<p>Additionally, if <b>GD_DESYNC_REOPEN</b> is used, this function may fail for any of the reasons listed in the <b>gd_discard</b>(3) and <b>gd_cbopen</b>(3) manual pages.</p>
<p>The error code is also stored in the <b>DIRFILE</b> object and may be retrieved after this function returns by calling <b>gd_error</b>(3). A descriptive error string for the error may be obtained by calling <b>gd_error_string</b>(3).</p>
 <h2>LIMITATIONS</h2>
<p>The current implementation uses file modification times as reported by <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2) to detect changes. These times have a granularity of, at best, one second. As a result, desynchronisation will not be detected in the case when a fragment is modified, then GetData reads it, then the fragment is modified again, all within one second. The caller may wish to perform its own monitoring using the pathnames returned by <b>gd_fragmentname</b>(3).</p>
<p>On systems lacking a POSIX.1-2008 conformant <b><a href="/docs/linux/man/2-fstatat/">fstatat</a></b>(2) (q.v.), this function may always operate as if <b>GD_DESYNC_PATHCHECK</b> had been specified, regardless of the actual <i>flags</i>.</p>
 <h2>HISTORY</h2>
<p>The function <b>gd_desync</b>() appeared in GetData-0.8.0.</p>
<p>In GetData-0.10.0, the error return from this function changed from -1 to a negative-valued error code.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-fstatat/">fstatat</a></b>(2), <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2), <b>gd_cbopen</b>(3), <b>gd_discard</b>(3), <b>gd_error</b>(3), <b>gd_error_string</b>(3), <b>gd_parser_callback</b>(3)</p>

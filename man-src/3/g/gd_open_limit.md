---
title: "gd_open_limit(3)"
name: "gd_open_limit"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_open_limit/"
description: "gd_open_limit – set a Dirfile's allowed number of open files"
---

<p>gd_open_limit – set a Dirfile's allowed number of open files</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
long gd_open_limit(DIRFILE *dirfile, long limit);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_open_limit</b>() function can be used to limit the number of <b>RAW</b> file descriptors which GetData simultaneously holds open in the open <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5) database specified by <i>dirfile</i>. This function can also be used to report the current number of open files, or the current limit. When limiting is active, to stay below the limit, GetData will automatically close the least recently accessed <b>RAW</b> fields (as if <b>gd_raw_close</b>(3) were called), when needed.</p>
<p>The default value for the limit is zero, indicating that limiting is disabled. In this case, GetData will never automatically close open <b>RAW</b> fields. To enable limiting call this function with a positive value for <i>limit</i>. If limited, the minimum limit is two; if this function is passed a <i>limit</i> of one, it will behave as if the value 2 were passed instead.</p>
<p>When setting a limit, this function will immediately close enough <b>RAW</b> fields to remain below the specified limit.</p>
<p>The argument <i>limit</i> may alternately be one of the following special values:</p>
<dl> 
<dt><b>GD_OLIMIT_NONE (=0)</b></dt> 
<dd>Disable limiting, if it was previously active.</dd> 
<dt><b>GD_OLIMIT_CURRENT</b></dt> 
<dd>Do nothing other than report the current limit. This is equivalent to calling this function with <i>limit</i> equal to the current limit.</dd> 
<dt><b>GD_OLIMIT_COUNT</b></dt> 
<dd>Instead of returning the current limit, return the current number filed descriptors for this dirfile. The current limit is not changed.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>If <i>limit</i> is <b>GD_OLIMIT_COUNT</b>, then the current number of file descriptors in use by this dirfile is returned, or zero if limiting is disabled (i.e. the limit is zero).</p>
<p>For other values of <i>limit</i>, if successful, this function returns the open field limit, after possibly modifying it. This limit is never negative. It will be zero if limiting is disabled.</p>
<p>If <i>limit</i> is one of the special values <b>GD_OLIMIT_COUNT</b>, <b>GD_OLIMIT_CURRENT</b>, or <b>GD_OLIMIT_NONE (=0),</b> then this function always succeeds. Otherwise, on error, <b>gd_open_limit</b>() returns a negative-valued error code. Possible error codes are:</p>
<dl> 
<dt><b>GD_E_ALLOC</b></dt> 
<dd>The library was unable to allocate memory.</dd> 
<dt><b>GD_E_BAD_DIRFILE</b></dt> 
<dd>The supplied dirfile was invalid.</dd> 
<dt><b>GD_E_IO</b></dt> 
<dd>An I/O error occurred while trying to write modified data to disk as a result in a reduction of the open field limit.</dd>
</dl>
<p>The error code is also stored in the <b>DIRFILE</b> object and may be retrieved after this function returns by calling <b>gd_error</b>(3). A descriptive error string for the error may be obtained by calling <b>gd_error_string</b>(3).</p>

 <h2>NOTES</h2>
<p>The file descriptors tracked by this functionality are only those associated with <b>RAW</b> fields which are held open across function calls. During the course of any library call, GetData may temporarily exceed a file descriptor limit set with this function without triggering an automatic close. Some headroom is always a good idea.</p>
<p>Furthermore, this limit is specific to the specified <i>dirfile</i>. It is not a global limit for the whole GetData library. If a process has multiple <b>DIRFILE</b>s open, each of them has its own limit (or is unlimited), even though they all draw from the same limited pool of file descriptors.</p>
<p>In some cases, usually when writing to a compressed <b>RAW</b> field, two file descriptors may be held open for a single field.</p>
 <h2>HISTORY</h2>
<p>The <b>gd_open_limit</b>() function appeared in GetData-0.11.0.</p>
 <h2>SEE ALSO</h2>
<p><b>gd_error</b>(3), <b>gd_error_string</b>(3), <b>gd_open</b>(3), <b>gd_raw_close</b>(3), <b><a href="/docs/linux/man/3-getrlimit/">getrlimit</a></b>(3), <b><a href="/docs/linux/man/3-ulimit/">ulimit</a></b>(3), <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5)</p>

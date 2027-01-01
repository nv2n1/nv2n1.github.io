---
title: "gd_dirfilename(3)"
name: "gd_dirfilename"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_dirfilename/"
description: "gd_dirfilename – retrieve the name of a Dirfile"
---

<p>gd_dirfilename – retrieve the name of a Dirfile</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
const char *gd_dirfilename(DIRFILE *dirfile);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_dirfilename</b>() function queries a <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5) database specified by <i>dirfile</i> and returns its name. The name of a dirfile is an absolute pathname which refers to the dirfile base directory.</p>
<p>The <i>dirfile</i> argument must point to a valid DIRFILE object previously created by a call to <b>gd_open</b>(3).</p>
 <h2>RETURN VALUE</h2>
<p>Upon successful completion, <b>gd_dirfilename</b>() returns a pointer to a constant string containing the pathname of the dirfile. On error, <b>gd_dirfilename</b>() returns NULL and stores a negative-valued error code in the <b>DIRFILE</b> object which may be retrieved by a subsequent call to <b>gd_error</b>(3). Possible error codes are:</p>
<dl> 
<dt><b>GD_E_BAD_DIRFILE</b></dt> 
<dd>The supplied dirfile was invalid.</dd>
</dl>
<p>A descriptive error string for the error may be obtained by calling <b>gd_error_string</b>(3).</p>
 <h2>HISTORY</h2>
<p>The function <b>dirfilename</b>() appeared in GetData-0.3.0.</p>
<p>In GetData-0.7.0, this function was renamed to <b>gd_dirfilename</b>().</p>
<p>In GetData-0.10.0, the error return from this function changed from -1 to a negative-valued error code.</p>
 <h2>SEE ALSO</h2>
<p><b>gd_open</b>(3), <b><a href="/docs/linux/man/7-path_resolution/">path_resolution</a></b>(7)</p>

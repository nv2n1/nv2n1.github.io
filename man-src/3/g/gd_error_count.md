---
title: "gd_error_count(3)"
name: "gd_error_count"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_error_count/"
description: "gd_error_count – report the number of errors encountered by the GetData library"
---

<p>gd_error_count – report the number of errors encountered by the GetData library</p>
 <h2>SYNOPSIS</h2>
<p>#inlcude &lt;getdata.h&gt;</p><pre><code>int gd_error_count(DIRFILE *dirfile);</code></pre><h2>DESCRIPTION</h2>
<p>The first time <b>gd_error_count</b>() is called with the DIRFILE object <i>dirfile</i>, it returns the number of errors encountered by the GetData library while operating on <i>dirfile</i> since its creation. Calling this function resets the internal count, so that subsequent calls to <b>gd_error_count</b>() return the number of errors encountered only since the previous call to this function, for the specified DIRFILE.</p>
<p>The errors themselves are not cached by the library. The error status of the <i>last</i> library call on <i>dirfile</i> (which might be <b>GD_E_OK</b>, indicating no error) can be obtained by calling <b>gd_error</b>(3).</p>
 <h2>RETURN VALUE</h2>
<p>The <b>gd_error_count</b>() function always returns the number of GetData errors encountered since the last time it was called, or since the dirfile was created. This will be zero, if no error has occurred over the given time.</p>
 <h2>HISTORY</h2>
<p>The <b>gd_error_count</b>() function appeared in GetData-0.8.0.</p>
 <h2>SEE ALSO</h2>
<p><b>gd_error</b>(3), <b>gd_error_string</b>(3)</p>

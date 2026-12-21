---

title: "canonicalize_file_name(3)"
name: "canonicalize_file_name"
section: "3"
letter: "c"
url: "/docs/linux/man/3-canonicalize_file_name/"
description: "canonicalize_file_name – return the canonicalized absolute pathname"
---

<p>canonicalize_file_name – return the canonicalized absolute pathname</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _GNU_SOURCE         /* See feature_test_macros(7) */
#include &lt;stdlib.h&gt;
char *canonicalize_file_name(const char *path);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>canonicalize_file_name</b>() function returns a null-terminated string containing the canonicalized absolute pathname corresponding to <i>path</i>. In the returned string, symbolic links are resolved, as are <i>.</i> and <i>..</i> pathname components. Consecutive slash (<i>/</i>) characters are replaced by a single slash.</p>
<p>The returned string is dynamically allocated by <b>canonicalize_file_name</b>() and the caller should deallocate it with <b><a href="/docs/linux/man/3-free/">free</a></b>(3) when it is no longer required.</p>
<p>The call <i>canonicalize_file_name(path)</i> is equivalent to the call:</p>

<pre>realpath(path, NULL);
</pre><h2>RETURN VALUE</h2>
<p>On success, <b>canonicalize_file_name</b>() returns a null-terminated string. On error (e.g., a pathname component is unreadable or does not exist), <b>canonicalize_file_name</b>() returns NULL and sets <i>errno</i> to indicate the error.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/3-realpath/">realpath</a></b>(3).</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>canonicalize_file_name ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>GNU.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-readlink/">readlink</a></b>(2), <b><a href="/docs/linux/man/3-realpath/">realpath</a></b>(3)</p>

---

title: "ctermid(3)"
name: "ctermid"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ctermid/"
description: "ctermid – get controlling terminal name"
---

<p>ctermid – get controlling terminal name</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio.h&gt;
char *ctermid(char *s);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>ctermid():</p><pre><code>    _POSIX_C_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p><b>ctermid</b>() returns a string which is the pathname for the current controlling terminal for this process. If <i>s</i> is NULL, a static buffer is used, otherwise <i>s</i> points to a buffer used to hold the terminal pathname. The symbolic constant <b>L_ctermid</b> is the maximum number of characters in the returned pathname.</p> <h2>RETURN VALUE</h2>
<p>The pointer to the pathname.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>ctermid ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, Svr4.</p> <h2>BUGS</h2>
<p>The returned pathname may not uniquely identify the controlling terminal; it may, for example, be <i>/dev/tty</i>.</p>
<p>It is not assured that the program can open the terminal.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ttyname/">ttyname</a></b>(3)</p>

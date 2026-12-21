---

title: "fileno(3)"
name: "fileno"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fileno/"
description: "fileno – obtain file descriptor of a stdio stream"
---

<p>fileno – obtain file descriptor of a stdio stream</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio.h&gt;
int fileno(FILE *stream);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>fileno():</p><pre><code>    _POSIX_C_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>fileno</b>() examines the argument <i>stream</i> and returns the integer file descriptor used to implement this stream. The file descriptor is still owned by <i>stream</i> and will be closed when <b><a href="/docs/linux/man/3-fclose/">fclose</a></b>(3) is called. Duplicate the file descriptor with <b><a href="/docs/linux/man/2-dup/">dup</a></b>(2) before passing it to code that might close it.</p>
<p>For the nonlocking counterpart, see <b><a href="/docs/linux/man/3-unlocked_stdio/">unlocked_stdio</a></b>(3).</p> <h2>RETURN VALUE</h2>
<p>On success, <b>fileno</b>() returns the file descriptor associated with <i>stream</i>. On failure, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EBADF</b></dt> 
<dd><i>stream</i> is not associated with a file.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>fileno ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-open/">open</a></b>(2), <b><a href="/docs/linux/man/3-fdopen/">fdopen</a></b>(3), <b><a href="/docs/linux/man/3-stdio/">stdio</a></b>(3), <b><a href="/docs/linux/man/3-unlocked_stdio/">unlocked_stdio</a></b>(3)</p>

---

title: "isatty(3)"
name: "isatty"
section: "3"
letter: "i"
url: "/docs/linux/man/3-isatty/"
description: "isatty – test whether a file descriptor refers to a terminal"
---

<p>isatty – test whether a file descriptor refers to a terminal</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
int isatty(int fd);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>isatty</b>() function tests whether <i>fd</i> is an open file descriptor referring to a terminal.</p> <h2>RETURN VALUE</h2>
<p><b>isatty</b>() returns 1 if <i>fd</i> is an open file descriptor referring to a terminal; otherwise 0 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EBADF</b></dt> 
<dd><i>fd</i> is not a valid file descriptor.</dd> 
<dt><b>ENOTTY</b></dt> 
<dd><i>fd</i> refers to a file other than a terminal. On some older kernels, some types of files resulted in the error <b>EINVAL</b> in this case (which is a violation of POSIX, which specifies the error <b>ENOTTY</b>).</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>isatty ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, SVr4, 4.3BSD.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-fstat/">fstat</a></b>(2), <b><a href="/docs/linux/man/3-ttyname/">ttyname</a></b>(3)</p>

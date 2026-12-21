---

title: "tcsendbreak(3)"
name: "tcsendbreak"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcsendbreak/"
description: "tcsendbreak – send a continuous stream of zero-valued bits"
---

<p>tcsendbreak – send a continuous stream of zero-valued bits</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;termios.h&gt;
int tcsendbreak(int fd, int duration);</code></pre><h2>DESCRIPTION</h2>
<p><b>tcsendbreak</b>() transmits a continuous stream of zero-valued bits for a specific duration, if the terminal is using asynchronous serial data transmission.</p>
<p>If <i>duration</i> is zero, it transmits zero-valued bits for at least 0.25 seconds, and not more than 0.5 seconds.</p>
<p>If <i>duration</i> is not zero, it sends zero-valued bits for some implementation-defined length of time.</p>
<p>If the terminal is not using asynchronous serial data transmission, <b>tcsendbreak</b>() returns without taking any action.</p> <h2>RETURN VALUE</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>on success.</dd> 
<dt><b>-1</b></dt> 
<dd>on failure and set <i>errno</i> to indicate the error.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>tcsendbreak ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>VERSIONS</h2>
<p>The effect of a nonzero <i>duration</i> with <b>tcsendbreak</b>() varies. SunOS specifies a break of <i>duration * N</i> seconds, where <i>N</i> is at least 0.25, and not more than 0.5. Linux, AIX, DU, Tru64 send a break of <i>duration</i> milliseconds. FreeBSD and NetBSD and HP-UX and MacOS ignore the value of <i>duration</i>. Under Solaris and UnixWare, <b>tcsendbreak</b>() with nonzero <i>duration</i> behaves like <b><a href="/docs/linux/man/3-tcdrain/">tcdrain</a></b>(3).</p> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-tcdrain/">tcdrain</a></b>(3), <b><a href="/docs/linux/man/3-tcflush/">tcflush</a></b>(3), <b><a href="/docs/linux/man/3-tcflow/">tcflow</a></b>(3), <b>termios</b>(7)</p>

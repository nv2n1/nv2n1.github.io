---
title: "tcgetsid(3)"
name: "tcgetsid"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcgetsid/"
description: "tcgetsid – get session ID"
---

<p>tcgetsid – get session ID</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _XOPEN_SOURCE 500        /* See feature_test_macros(7) */
#include &lt;termios.h&gt;
pid_t tcgetsid(int fd);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>tcgetsid</b>() returns the session ID of the current session that has the terminal associated to <i>fd</i> as controlling terminal. This terminal must be the controlling terminal of the calling process.</p> <h2>RETURN VALUE</h2>
<p>When <i>fd</i> refers to the controlling terminal of our session, the function <b>tcgetsid</b>() will return the session ID of this session. Otherwise, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EBADF</b></dt> 
<dd><i>fd</i> is not a valid file descriptor.</dd> 
<dt><b>ENOTTY</b></dt> 
<dd>The calling process does not have a controlling terminal, or it has one but it is not described by <i>fd</i>.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>tcgetsid ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>glibc 2.1. POSIX.1-2001.</p>
<p>This function is implemented via the <b>TIOCGSID</b> <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2), present since Linux 2.1.71.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-getsid/">getsid</a></b>(2)</p>

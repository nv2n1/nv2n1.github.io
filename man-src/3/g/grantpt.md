---

title: "grantpt(3)"
name: "grantpt"
section: "3"
letter: "g"
url: "/docs/linux/man/3-grantpt/"
description: "grantpt – grant access to the slave pseudoterminal"
---

<p>grantpt – grant access to the slave pseudoterminal</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _XOPEN_SOURCE
#include &lt;stdlib.h&gt;
int grantpt(int fd);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>grantpt():</p><pre><code>    Since glibc 2.24:
        _XOPEN_SOURCE &gt;= 500
    glibc 2.23 and earlier:
        _XOPEN_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>grantpt</b>() function changes the mode and owner of the slave pseudoterminal device corresponding to the master pseudoterminal referred to by the file descriptor <i>fd</i>. The user ID of the slave is set to the real UID of the calling process. The group ID is set to an unspecified value (e.g., <i>tty</i>). The mode of the slave is set to 0620 (crw--w----).</p>
<p>The behavior of <b>grantpt</b>() is unspecified if a signal handler is installed to catch <b>SIGCHLD</b> signals.</p> <h2>RETURN VALUE</h2>
<p>When successful, <b>grantpt</b>() returns 0. Otherwise, it returns -1 and sets <i>errno</i> to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>The corresponding slave pseudoterminal could not be accessed.</dd> 
<dt><b>EBADF</b></dt> 
<dd>The <i>fd</i> argument is not a valid open file descriptor.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The <i>fd</i> argument is valid but not associated with a master pseudoterminal.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>grantpt ()</td> <td>Thread safety</td> <td>MT-Safe locale</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>glibc 2.1. POSIX.1-2001.</p>
<p>This is part of the UNIX 98 pseudoterminal support, see <b><a href="/docs/linux/man/4-pts/">pts</a></b>(4).</p>
<p>Historical systems implemented this function via a set-user-ID helper binary called &quot;pt_chown&quot;. glibc on Linux before glibc 2.33 could do so as well, in order to support configurations with only BSD pseudoterminals; this support has been removed. On modern systems this is either a no-op —with permissions configured on pty allocation, as is the case on Linux— or an <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-open/">open</a></b>(2), <b><a href="/docs/linux/man/3-posix_openpt/">posix_openpt</a></b>(3), <b><a href="/docs/linux/man/3-ptsname/">ptsname</a></b>(3), <b><a href="/docs/linux/man/3-unlockpt/">unlockpt</a></b>(3), <b><a href="/docs/linux/man/4-pts/">pts</a></b>(4), <b><a href="/docs/linux/man/7-pty/">pty</a></b>(7)</p>

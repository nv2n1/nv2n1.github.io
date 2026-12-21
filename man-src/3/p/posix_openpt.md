---
title: "posix_openpt(3)"
name: "posix_openpt"
section: "3"
letter: "p"
url: "/docs/linux/man/3-posix_openpt/"
description: "posix_openpt – open a pseudoterminal device"
---

<p>posix_openpt – open a pseudoterminal device</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdlib.h&gt;
#include &lt;fcntl.h&gt;
int posix_openpt(int flags);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>posix_openpt():</p><pre><code>    _XOPEN_SOURCE &gt;= 600</code></pre><h2>DESCRIPTION</h2>
<p>The <b>posix_openpt</b>() function opens an unused pseudoterminal master device, returning a file descriptor that can be used to refer to that device.</p>
<p>The <i>flags</i> argument is a bit mask that ORs together zero or more of the following flags:</p>
<dl> 
<dt><b>O_RDWR</b></dt> 
<dd>Open the device for both reading and writing. It is usual to specify this flag.</dd> 
<dt><b>O_NOCTTY</b></dt> 
<dd>Do not make this device the controlling terminal for the process.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, <b>posix_openpt</b>() returns a file descriptor (a nonnegative integer) which is the lowest numbered unused file descriptor. On failure, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-open/">open</a></b>(2).</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>posix_openpt ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>glibc 2.2.1. POSIX.1-2001.</p>
<p>It is part of the UNIX 98 pseudoterminal support (see <b><a href="/docs/linux/man/4-pts/">pts</a></b>(4)).</p> <h2>NOTES</h2>
<p>Some older UNIX implementations that support System V (aka UNIX 98) pseudoterminals don't have this function, but it can be easily implemented by opening the pseudoterminal multiplexer device:</p>

<pre>int
posix_openpt(int flags)
{
    return open(&quot;/dev/ptmx&quot;, flags);
}
</pre><p>Calling <b>posix_openpt</b>() creates a pathname for the corresponding pseudoterminal slave device. The pathname of the slave device can be obtained using <b><a href="/docs/linux/man/3-ptsname/">ptsname</a></b>(3). The slave device pathname exists only as long as the master device is open.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-open/">open</a></b>(2), <b><a href="/docs/linux/man/3-getpt/">getpt</a></b>(3), <b><a href="/docs/linux/man/3-grantpt/">grantpt</a></b>(3), <b><a href="/docs/linux/man/3-ptsname/">ptsname</a></b>(3), <b><a href="/docs/linux/man/3-unlockpt/">unlockpt</a></b>(3), <b><a href="/docs/linux/man/4-pts/">pts</a></b>(4), <b><a href="/docs/linux/man/7-pty/">pty</a></b>(7)</p>

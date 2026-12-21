---
title: "siginterrupt(3)"
name: "siginterrupt"
section: "3"
letter: "s"
url: "/docs/linux/man/3-siginterrupt/"
description: "siginterrupt – allow signals to interrupt system calls"
---

<p>siginterrupt – allow signals to interrupt system calls</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;signal.h&gt;
[[deprecated]] int siginterrupt(int sig, int flag);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>siginterrupt():</p><pre><code>    _XOPEN_SOURCE &gt;= 500
        || /* Since glibc 2.12: */ _POSIX_C_SOURCE &gt;= 200809L
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>siginterrupt</b>() function changes the restart behavior when a system call is interrupted by the signal <i>sig</i>. If the <i>flag</i> argument is false (0), then system calls will be restarted if interrupted by the specified signal <i>sig</i>. This is the default behavior in Linux.</p>
<p>If the <i>flag</i> argument is true (1) and no data has been transferred, then a system call interrupted by the signal <i>sig</i> will return -1 and <i>errno</i> will be set to <b>EINTR</b>.</p>
<p>If the <i>flag</i> argument is true (1) and data transfer has started, then the system call will be interrupted and will return the actual amount of data transferred.</p> <h2>RETURN VALUE</h2>
<p>The <b>siginterrupt</b>() function returns 0 on success. It returns -1 if the signal number <i>sig</i> is invalid, with <i>errno</i> set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The specified signal number is invalid.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>siginterrupt ()</td> <td>Thread safety</td> <td>MT-Unsafe const:sigintr</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>4.3BSD, POSIX.1-2001. Obsolete in POSIX.1-2008, recommending the use of <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2) with the <b>SA_RESTART</b> flag instead.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-signal/">signal</a></b>(2)</p>

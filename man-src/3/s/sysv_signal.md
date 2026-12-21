---
title: "sysv_signal(3)"
name: "sysv_signal"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sysv_signal/"
description: "sysv_signal – signal handling with System V semantics"
---

<p>sysv_signal – signal handling with System V semantics</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _GNU_SOURCE         /* See feature_test_macros(7) */
#include &lt;signal.h&gt;
typedef typeof(void (int))  *sighandler_t;
sighandler_t sysv_signal(int signum, sighandler_t handler);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>sysv_signal</b>() function takes the same arguments, and performs the same task, as <b><a href="/docs/linux/man/2-signal/">signal</a></b>(2).</p>
<p>However <b>sysv_signal</b>() provides the System V unreliable signal semantics, that is: a) the disposition of the signal is reset to the default when the handler is invoked; b) delivery of further instances of the signal is not blocked while the signal handler is executing; and c) if the handler interrupts (certain) blocking system calls, then the system call is not automatically restarted.</p> <h2>RETURN VALUE</h2>
<p>The <b>sysv_signal</b>() function returns the previous value of the signal handler, or <b>SIG_ERR</b> on error.</p> <h2>ERRORS</h2>
<p>As for <b><a href="/docs/linux/man/2-signal/">signal</a></b>(2).</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>sysv_signal ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>VERSIONS</h2>
<p>Use of <b>sysv_signal</b>() should be avoided; use <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2) instead.</p>
<p>On older Linux systems, <b>sysv_signal</b>() and <b><a href="/docs/linux/man/2-signal/">signal</a></b>(2) were equivalent. But on newer systems, <b><a href="/docs/linux/man/2-signal/">signal</a></b>(2) provides reliable signal semantics; see <b><a href="/docs/linux/man/2-signal/">signal</a></b>(2) for details.</p>
<p>The use of <i>sighandler_t</i> is a GNU extension; this type is defined only if the <b>_GNU_SOURCE</b> feature test macro is defined.</p> <h2>STANDARDS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2), <b><a href="/docs/linux/man/2-signal/">signal</a></b>(2), <b><a href="/docs/linux/man/3-bsd_signal/">bsd_signal</a></b>(3), <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7)</p>

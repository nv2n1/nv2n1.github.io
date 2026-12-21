---

title: "bsd_signal(3)"
name: "bsd_signal"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bsd_signal/"
description: "bsd_signal – signal handling with BSD semantics"
---

<p>bsd_signal – signal handling with BSD semantics</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;signal.h&gt;
typedef typeof(void (int))  *sighandler_t;
sighandler_t bsd_signal(int signum, sighandler_t handler);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>bsd_signal():</p><pre><code>    Since glibc 2.26:
        _XOPEN_SOURCE &gt;= 500
            &amp;&amp; ! (_POSIX_C_SOURCE &gt;= 200809L)
    glibc 2.25 and earlier:
        _XOPEN_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>bsd_signal</b>() function takes the same arguments, and performs the same task, as <b><a href="/docs/linux/man/2-signal/">signal</a></b>(2).</p>
<p>The difference between the two is that <b>bsd_signal</b>() is guaranteed to provide reliable signal semantics, that is: a) the disposition of the signal is not reset to the default when the handler is invoked; b) delivery of further instances of the signal is blocked while the signal handler is executing; and c) if the handler interrupts a blocking system call, then the system call is automatically restarted. A portable application cannot rely on <b><a href="/docs/linux/man/2-signal/">signal</a></b>(2) to provide these guarantees.</p> <h2>RETURN VALUE</h2>
<p>The <b>bsd_signal</b>() function returns the previous value of the signal handler, or <b>SIG_ERR</b> on error.</p> <h2>ERRORS</h2>
<p>As for <b><a href="/docs/linux/man/2-signal/">signal</a></b>(2).</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>bsd_signal ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>VERSIONS</h2>
<p>Use of <b>bsd_signal</b>() should be avoided; use <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2) instead.</p>
<p>On modern Linux systems, <b>bsd_signal</b>() and <b><a href="/docs/linux/man/2-signal/">signal</a></b>(2) are equivalent. But on older systems, <b><a href="/docs/linux/man/2-signal/">signal</a></b>(2) provided unreliable signal semantics; see <b><a href="/docs/linux/man/2-signal/">signal</a></b>(2) for details.</p>
<p>The use of <i>sighandler_t</i> is a GNU extension; this type is defined only if the <b>_GNU_SOURCE</b> feature test macro is defined.</p> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>4.2BSD, POSIX.1-2001. Removed in POSIX.1-2008, recommending the use of <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2) instead.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2), <b><a href="/docs/linux/man/2-signal/">signal</a></b>(2), <b><a href="/docs/linux/man/3-sysv_signal/">sysv_signal</a></b>(3), <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7)</p>

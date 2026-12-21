---

title: "getsid(2)"
name: "getsid"
section: "2"
letter: "g"
url: "/docs/linux/man/2-getsid/"
description: "getsid – get session ID"
---

<p>getsid – get session ID</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
pid_t getsid(pid_t pid);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>getsid():</p><pre><code>    _XOPEN_SOURCE &gt;= 500
        || /* Since glibc 2.12: */ _POSIX_C_SOURCE &gt;= 200809L</code></pre><h2>DESCRIPTION</h2>
<p><b>getsid</b>() returns the session ID of the process with process ID <i>pid</i>. If <i>pid</i> is 0, <b>getsid</b>() returns the session ID of the calling process.</p> <h2>RETURN VALUE</h2>
<p>On success, a session ID is returned. On error, <i>(pid_t) -1</i> is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EPERM</b></dt> 
<dd>A process with process ID <i>pid</i> exists, but it is not in the same session as the calling process, and the implementation considers this an error.</dd> 
<dt><b>ESRCH</b></dt> 
<dd>No process with process ID <i>pid</i> was found.</dd>
</dl> <h2>VERSIONS</h2>
<p>Linux does not return <b>EPERM</b>.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>SVr4, SUSv1, Linux 2.0, POSIX.1-2001 XSI, POSIX.1-2008.</p> <h2>NOTES</h2>
<p>See <b><a href="/docs/linux/man/7-credentials/">credentials</a></b>(7) for a description of sessions and session IDs.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-getpgid/">getpgid</a></b>(2), <b><a href="/docs/linux/man/2-setsid/">setsid</a></b>(2), <b><a href="/docs/linux/man/7-credentials/">credentials</a></b>(7)</p>

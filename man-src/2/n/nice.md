---

title: "nice(2)"
name: "nice"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nice/"
description: "nice – change process priority"
---

<p>nice – change process priority</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
int nice(int inc);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>nice():</p><pre><code>    _XOPEN_SOURCE
        || /* Since glibc 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p><b>nice</b>() adds <i>inc</i> to the nice value for the calling thread. (A higher nice value means a lower priority.)</p>
<p>The range of the nice value is +19 (low priority) to -20 (high priority). Attempts to set a nice value outside the range are clamped to the range.</p>
<p>Traditionally, only a privileged process could lower the nice value (i.e., set a higher priority). However, since Linux 2.6.12, an unprivileged process can decrease the nice value of a target process that has a suitable <b>RLIMIT_NICE</b> soft limit; see <b><a href="/docs/linux/man/2-getrlimit/">getrlimit</a></b>(2) for details.</p> <h2>RETURN VALUE</h2>
<p>On success, the new nice value is returned (but see VERSIONS below). On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p>
<p>A successful call can legitimately return -1. To detect an error, set <i>errno</i> to 0 before the call, and check whether it is nonzero after <b>nice</b>() returns -1.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EPERM</b></dt> 
<dd>The calling process attempted to increase its priority by supplying a negative <i>inc</i> but has insufficient privileges. Under Linux, the <b>CAP_SYS_NICE</b> capability is required. (But see the discussion of the <b>RLIMIT_NICE</b> resource limit in <b><a href="/docs/linux/man/2-setrlimit/">setrlimit</a></b>(2).)</dd>
</dl> <h2>VERSIONS</h2> <h3>C library/kernel differences</h3>
<p>POSIX.1 specifies that <b>nice</b>() should return the new nice value. However, the raw Linux system call returns 0 on success. Likewise, the <b>nice</b>() wrapper function provided in glibc 2.2.3 and earlier returns 0 on success.</p>
<p>Since glibc 2.2.4, the <b>nice</b>() wrapper function provided by glibc provides conformance to POSIX.1 by calling <b><a href="/docs/linux/man/2-getpriority/">getpriority</a></b>(2) to obtain the new nice value, which is then returned to the caller.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, SVr4, 4.3BSD.</p> <h2>NOTES</h2>
<p>For further details on the nice value, see <b><a href="/docs/linux/man/7-sched/">sched</a></b>(7).</p>
<p><i>Note</i>: the addition of the &quot;autogroup&quot; feature in Linux 2.6.38 means that the nice value no longer has its traditional effect in many circumstances. For details, see <b><a href="/docs/linux/man/7-sched/">sched</a></b>(7).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-nice/">nice</a></b>(1), <b><a href="/docs/linux/man/1-renice/">renice</a></b>(1), <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2), <b><a href="/docs/linux/man/2-getpriority/">getpriority</a></b>(2), <b><a href="/docs/linux/man/2-getrlimit/">getrlimit</a></b>(2), <b><a href="/docs/linux/man/2-setpriority/">setpriority</a></b>(2), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7), <b><a href="/docs/linux/man/7-sched/">sched</a></b>(7)</p>

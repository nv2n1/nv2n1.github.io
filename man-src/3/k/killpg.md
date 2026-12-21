---

title: "killpg(3)"
name: "killpg"
section: "3"
letter: "k"
url: "/docs/linux/man/3-killpg/"
description: "killpg – send signal to a process group"
---

<p>killpg – send signal to a process group</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;signal.h&gt;
int killpg(int pgrp, int sig);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>killpg():</p><pre><code>    _XOPEN_SOURCE &gt;= 500
        || /* Since glibc 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p><b>killpg</b>() sends the signal <i>sig</i> to the process group <i>pgrp</i>. See <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7) for a list of signals.</p>
<p>If <i>pgrp</i> is 0, <b>killpg</b>() sends the signal to the calling process's process group. (POSIX says: if <i>pgrp</i> is less than or equal to 1, the behavior is undefined.)</p>
<p>For the permissions required to send a signal to another process, see <b><a href="/docs/linux/man/2-kill/">kill</a></b>(2).</p> <h2>RETURN VALUE</h2>
<p>On success, zero is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>sig</i> is not a valid signal number.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The process does not have permission to send the signal to any of the target processes. For the required permissions, see <b><a href="/docs/linux/man/2-kill/">kill</a></b>(2).</dd> 
<dt><b>ESRCH</b></dt> 
<dd>No process can be found in the process group specified by <i>pgrp</i>.</dd> 
<dt><b>ESRCH</b></dt> 
<dd>The process group was given as 0 but the sending process does not have a process group.</dd>
</dl> <h2>VERSIONS</h2>
<p>There are various differences between the permission checking in BSD-type systems and System V-type systems. See the POSIX rationale for <b>kill</b>(3p). A difference not mentioned by POSIX concerns the return value <b>EPERM</b>: BSD documents that no signal is sent and <b>EPERM</b> returned when the permission check failed for at least one target process, while POSIX documents <b>EPERM</b> only when the permission check failed for all target processes.</p> <h3>C library/kernel differences</h3>
<p>On Linux, <b>killpg</b>() is implemented as a library function that makes the call <i>kill(-pgrp, sig)</i>.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, SVr4, 4.4BSD (first appeared in 4BSD).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-getpgrp/">getpgrp</a></b>(2), <b><a href="/docs/linux/man/2-kill/">kill</a></b>(2), <b><a href="/docs/linux/man/2-signal/">signal</a></b>(2), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7), <b><a href="/docs/linux/man/7-credentials/">credentials</a></b>(7)</p>

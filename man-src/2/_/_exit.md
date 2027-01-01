---
title: "_exit(2)"
name: "_exit"
section: "2"
letter: "_"
url: "/docs/linux/man/2-_exit/"
description: "_exit – terminate the calling process"
---

<p><code>_exit</code> – terminate the calling process</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
void
_exit(int status);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>_exit</code>() system call terminates a process with the following consequences:</p>
<ul> <li>All of the descriptors open in the calling process are closed. This may entail delays, for example, waiting for output to drain; a process in this state may not be killed, as it is already dying.</li> <li>If the parent process of the calling process has an outstanding <a href="/docs/linux/man/2-wait/">wait</a>(2) call or catches the <code>SIGCHLD</code> signal, it is notified of the calling process's termination and the <var>status</var> is set as defined by <a href="/docs/linux/man/2-wait/">wait</a>(2).</li> <li>The parent process-ID of all of the calling process's existing child processes are set to the process-ID of the calling process's reaper; the reaper (normally the initialization process) inherits each of these processes (see procctl(2), <a href="/docs/linux/man/8-init/">init</a>(8) and the DEFINITIONS section of <a href="/docs/linux/man/2-intro/">intro</a>(2)).</li> <li>If the termination of the process causes any process group to become orphaned (usually because the parents of all members of the group have now exited; see “orphaned process group” in <a href="/docs/linux/man/2-intro/">intro</a>(2)), and if any member of the orphaned group is stopped, the <code>SIGHUP</code> signal and the <code>SIGCONT</code> signal are sent to all members of the newly-orphaned process group.</li> <li>If the process is a controlling process (see <a href="/docs/linux/man/2-intro/">intro</a>(2)), the <code>SIGHUP</code> signal is sent to the foreground process group of the controlling terminal, and all current access to the controlling terminal is revoked.</li>
</ul>
<p>Most C programs call the library routine <a href="/docs/linux/man/3-exit/">exit</a>(3), which flushes buffers, closes streams, unlinks temporary files, etc., before calling <code>_exit</code>().</p> <h2>RETURN VALUES</h2>
<p>The <code>_exit</code>() system call can never return.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-fork/">fork</a>(2), <a href="/docs/linux/man/2-sigaction/">sigaction</a>(2), <a href="/docs/linux/man/2-wait/">wait</a>(2), <a href="/docs/linux/man/3-exit/">exit</a>(3), <a href="/docs/linux/man/8-init/">init</a>(8)</p> <h2>STANDARDS</h2>
<p>The <code>_exit</code>() system call is expected to conform to IEEE Std 1003.1-1990 (“POSIX.1”).</p> <h2>HISTORY</h2>
<p>The <code>_exit</code>() function appeared in Version 7 AT&amp;T UNIX.</p>

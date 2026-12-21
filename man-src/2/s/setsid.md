---

title: "setsid(2)"
name: "setsid"
section: "2"
letter: "s"
url: "/docs/linux/man/2-setsid/"
description: "setsid – creates a session and sets the process group ID"
---

<p>setsid – creates a session and sets the process group ID</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
pid_t setsid(void);</code></pre><h2>DESCRIPTION</h2>
<p><b>setsid</b>() creates a new session if the calling process is not a process group leader. The calling process is the leader of the new session (i.e., its session ID is made the same as its process ID). The calling process also becomes the process group leader of a new process group in the session (i.e., its process group ID is made the same as its process ID).</p>
<p>The calling process will be the only process in the new process group and in the new session.</p>
<p>Initially, the new session has no controlling terminal. For details of how a session acquires a controlling terminal, see <b><a href="/docs/linux/man/7-credentials/">credentials</a></b>(7).</p> <h2>RETURN VALUE</h2>
<p>On success, the (new) session ID of the calling process is returned. On error, <i>(pid_t) -1</i> is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EPERM</b></dt> 
<dd>The process group ID of any process equals the PID of the calling process. Thus, in particular, <b>setsid</b>() fails if the calling process is already a process group leader.</dd>
</dl> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, SVr4.</p> <h2>NOTES</h2>
<p>A child created via <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) inherits its parent's session ID. The session ID is preserved across an <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2).</p>
<p>A process group leader is a process whose process group ID equals its PID. Disallowing a process group leader from calling <b>setsid</b>() prevents the possibility that a process group leader places itself in a new session while other processes in the process group remain in the original session; such a scenario would break the strict two-level hierarchy of sessions and process groups. In order to be sure that <b>setsid</b>() will succeed, call <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) and have the parent <b>_exit</b>(3), while the child (which by definition can't be a process group leader) calls <b>setsid</b>().</p>
<p>If a session has a controlling terminal, and the <b>CLOCAL</b> flag for that terminal is not set, and a terminal hangup occurs, then the session leader is sent a <b>SIGHUP</b> signal.</p>
<p>If a process that is a session leader terminates, then a <b>SIGHUP</b> signal is sent to each process in the foreground process group of the controlling terminal.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-setsid/">setsid</a></b>(1), <b><a href="/docs/linux/man/2-getsid/">getsid</a></b>(2), <b><a href="/docs/linux/man/2-setpgid/">setpgid</a></b>(2), <b><a href="/docs/linux/man/2-setpgrp/">setpgrp</a></b>(2), <b><a href="/docs/linux/man/3-tcgetsid/">tcgetsid</a></b>(3), <b><a href="/docs/linux/man/7-credentials/">credentials</a></b>(7), <b><a href="/docs/linux/man/7-sched/">sched</a></b>(7)</p>

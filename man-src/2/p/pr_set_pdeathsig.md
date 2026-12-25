---
title: "PR_SET_PDEATHSIG(2)"
name: "pr_set_pdeathsig"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pr_set_pdeathsig/"
description: "pr_set_pdeathsig – set the parent-death signal of the calling process"
---

<p>PR_SET_PDEATHSIG – set the parent-death signal of the calling process</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
int prctl(PR_SET_PDEATHSIG, long sig);</code></pre><h2>DESCRIPTION</h2>
<p>Set the parent-death signal of the calling process to <i>sig</i> (either a signal value in the range [<b>1</b>, <i>NSIG - 1</i>], or <b>0</b> to clear). This is the signal that the calling process will get when its parent dies.</p>
<p>The parent-death signal is sent upon subsequent termination of the parent thread and also upon termination of each subreaper process (see <b><a href="/docs/linux/man/2-pr_set_child_subreaper/">PR_SET_CHILD_SUBREAPER</a></b>(2const)) to which the caller is subsequently reparented. If the parent thread and all ancestor subreapers have already terminated by the time of the <b>PR_SET_PDEATHSIG</b> operation, then no parent-death signal is sent to the caller.</p>
<p>The parent-death signal is process-directed (see <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7)) and, if the child installs a handler using the <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2) <b>SA_SIGINFO</b> flag, the <i>si_pid</i> field of the <i>siginfo_t</i> argument of the handler contains the PID of the terminating parent process.</p>
<p>The parent-death signal setting is cleared for the child of a <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2). It is also (since Linux 2.4.36 / 2.6.23) cleared when executing a set-user-ID or set-group-ID binary, or a binary that has associated capabilities (see <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7)); otherwise, this value is preserved across <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2). The parent-death signal setting is also cleared upon changes to any of the following thread credentials: effective user ID, effective group ID, filesystem user ID, or filesystem group ID.</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>sig</i> is not a valid signal number.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.1.57.</p> <h2>CAVEATS</h2>
<p>The &quot;parent&quot; in this case is considered to be the <i>thread</i> that created this process. In other words, the signal will be sent when that thread terminates (via, for example, <b><a href="/docs/linux/man/3-pthread_exit/">pthread_exit</a></b>(3)), rather than after all of the threads in the parent process terminate.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2), <b><a href="/docs/linux/man/2-pr_get_pdeathsig/">PR_GET_PDEATHSIG</a></b>(2const)</p>

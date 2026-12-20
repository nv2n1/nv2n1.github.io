---

title: "kill(2)"
name: "kill"
section: "2"
letter: "k"
url: "/docs/linux/man/2-kill/"
description: "kill – send signal to a process"
---

<p>kill – send signal to a process</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;signal.h&gt;
int kill(pid_t pid, int sig);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>kill():</p><pre><code>    _POSIX_C_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>kill</b>() system call can be used to send any signal to any process group or process.</p>
<p>If <i>pid</i> is positive, then signal <i>sig</i> is sent to the process with the ID specified by <i>pid</i>.</p>
<p>If <i>pid</i> equals 0, then <i>sig</i> is sent to every process in the process group of the calling process.</p>
<p>If <i>pid</i> equals -1, then <i>sig</i> is sent to every process for which the calling process has permission to send signals, except for process 1 (<i>init</i>), but see below.</p>
<p>If <i>pid</i> is less than -1, then <i>sig</i> is sent to every process in the process group whose ID is <i>-pid</i>.</p>
<p>If <i>sig</i> is 0, then no signal is sent, but existence and permission checks are still performed; this can be used to check for the existence of a process ID or process group ID that the caller is permitted to signal.</p>
<p>For a process to have permission to send a signal, it must either be privileged (under Linux: have the <b>CAP_KILL</b> capability in the user namespace of the target process), or the real or effective user ID of the sending process must equal the real or saved set-user-ID of the target process. In the case of <b>SIGCONT</b>, it suffices when the sending and receiving processes belong to the same session. (Historically, the rules were different; see HISTORY.)</p> <h2>RETURN VALUE</h2>
<p>On success, zero is returned. If signals were sent to a process group, success means that at least one signal was delivered. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>An invalid signal was specified.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The calling process does not have permission to send the signal to any of the target processes.</dd> 
<dt><b>ESRCH</b></dt> 
<dd>The target process or process group does not exist. Note that an existing process might be a zombie, a process that has terminated execution, but has not yet been <b><a href="/docs/linux/man/2-wait/">wait</a></b>(2)ed for.</dd>
</dl> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>4.3BSD, SVr4, POSIX.1-1988.</p> <h3>Linux notes</h3>
<p>Across different kernel versions, Linux has enforced different rules for the permissions required for an unprivileged process to send a signal to another process. In Linux 1.0 to 1.2.2, a signal could be sent if the effective user ID of the sender matched effective user ID of the target, or the real user ID of the sender matched the real user ID of the target. From Linux 1.2.3 until 1.3.77, a signal could be sent if the effective user ID of the sender matched either the real or effective user ID of the target. The current rules, which conform to POSIX.1, were adopted in Linux 1.3.78.</p> <h2>NOTES</h2>
<p>The only signals that can be sent to process ID 1, the <i>init</i> process, are those for which <i>init</i> has explicitly installed signal handlers. This is done to assure the system is not brought down accidentally.</p>
<p>POSIX.1 requires that <i>kill(-1,sig)</i> send <i>sig</i> to all processes that the calling process may send signals to, except possibly for some implementation-defined system processes. Linux allows a process to signal itself, but on Linux the call <i>kill(-1,sig)</i> does not signal the calling process.</p>
<p>POSIX.1 requires that if a process sends a signal to itself, and the sending thread does not have the signal blocked, and no other thread has it unblocked or is waiting for it in <b><a href="/docs/linux/man/3-sigwait/">sigwait</a></b>(3), at least one unblocked signal must be delivered to the sending thread before the <b>kill</b>() returns.</p> <h2>BUGS</h2>
<p>In Linux 2.6 up to and including Linux 2.6.7, there was a bug that meant that when sending signals to a process group, <b>kill</b>() failed with the error <b>EPERM</b> if the caller did not have permission to send the signal to <i>any</i> (rather than <i>all</i>) of the members of the process group. Notwithstanding this error return, the signal was still delivered to all of the processes for which the caller had permission to signal.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-kill/">kill</a></b>(1), <b><a href="/docs/linux/man/2-pidfd_send_signal/">pidfd_send_signal</a></b>(2), <b><a href="/docs/linux/man/2-signal/">signal</a></b>(2), <b><a href="/docs/linux/man/2-tkill/">tkill</a></b>(2), <b>_exit</b>(3), <b><a href="/docs/linux/man/3-exit/">exit</a></b>(3), <b><a href="/docs/linux/man/3-killpg/">killpg</a></b>(3), <b><a href="/docs/linux/man/3-sigqueue/">sigqueue</a></b>(3), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7), <b><a href="/docs/linux/man/7-credentials/">credentials</a></b>(7), <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7)</p>

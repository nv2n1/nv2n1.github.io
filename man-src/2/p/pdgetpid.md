---
title: "pdgetpid(2)"
name: "pdgetpid"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pdgetpid/"
description: "pdfork, pdgetpid, pdkill – System calls to manage process descriptors"
---

<p><code>pdfork</code>, <code>pdgetpid</code>, <code>pdkill</code> – System calls to manage process descriptors</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/procdesc.h&gt;
pid_t
pdfork(int *fdp, int flags);
int
pdgetpid(int fd, pid_t *pidp);
int
pdkill(int fd, int signum);</code></pre><h2>DESCRIPTION</h2>
<p>Process descriptors are special file descriptors that represent processes, and are created using <code>pdfork</code>(), a variant of <a href="/docs/linux/man/2-fork/">fork</a>(2), which, if successful, returns a process descriptor in the integer pointed to by <var>fdp</var>. Processes created via <code>pdfork</code>() will not cause <code>SIGCHLD</code> on termination. <code>pdfork</code>() can accept the flags:</p>
<dl> 
<dt><code>PD_DAEMON</code></dt> 
<dd>Instead of the default terminate-on-close behaviour, allow the process to live until it is explicitly killed with <a href="/docs/linux/man/2-kill/">kill</a>(2). <p>This option is not permitted in capsicum(4) capability mode (see cap_enter(2)).</p> </dd>
</dl>
<dl> 
<dt><code>PD_CLOEXEC</code></dt> 
<dd>Set close-on-exec on process descriptor.</dd>
</dl>
<p><code>pdgetpid</code>() queries the process ID (PID) in the process descriptor <var>fd</var>.</p>
<p><code>pdkill</code>() is functionally identical to <a href="/docs/linux/man/2-kill/">kill</a>(2), except that it accepts a process descriptor, <var>fd</var>, rather than a PID.</p>
<p>The following system calls also have effects specific to process descriptors:</p>
<p><a href="/docs/linux/man/2-fstat/">fstat</a>(2) queries status of a process descriptor; currently only the <var>st_mode</var>, <var>st_birthtime</var>, <var>st_atime</var>, <var>st_ctime</var> and <var>st_mtime</var> fields are defined. If the owner read, write, and execute bits are set then the process represented by the process descriptor is still alive.</p>
<p><a href="/docs/linux/man/2-poll/">poll</a>(2) and <a href="/docs/linux/man/2-select/">select</a>(2) allow waiting for process state transitions; currently only <code>POLLHUP</code> is defined, and will be raised when the process dies. Process state transitions can also be monitored using kqueue(2) filter <code>EVFILT_PROCDESC</code>; currently only <code>NOTE_EXIT</code> is implemented.</p>
<p><a href="/docs/linux/man/2-close/">close</a>(2) will close the process descriptor unless <code>PD_DAEMON</code> is set; if the process is still alive and this is the last reference to the process descriptor, the process will be terminated with the signal <code>SIGKILL</code>.</p> <h2>RETURN VALUES</h2>
<p><code>pdfork</code>() returns a PID, 0 or -1, as <a href="/docs/linux/man/2-fork/">fork</a>(2) does.</p>
<p><code>pdgetpid</code>() and <code>pdkill</code>() return 0 on success and -1 on failure.</p> <h2>ERRORS</h2>
<p>These functions may return the same error numbers as their PID-based equivalents (e.g. <code>pdfork</code>() may return the same error numbers as <a href="/docs/linux/man/2-fork/">fork</a>(2)), with the following additions:</p>
<dl> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The signal number given to <code>pdkill</code>() is invalid.</dd> 
<dt>[<code>ENOTCAPABLE</code>]</dt> 
<dd>The process descriptor being operated on has insufficient rights (e.g. <code>CAP_PDKILL</code> for <code>pdkill</code>()).</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-close/">close</a>(2), <a href="/docs/linux/man/2-fork/">fork</a>(2), <a href="/docs/linux/man/2-fstat/">fstat</a>(2), <a href="/docs/linux/man/2-kill/">kill</a>(2), <a href="/docs/linux/man/2-poll/">poll</a>(2), kqueue(2), <a href="/docs/linux/man/2-wait4/">wait4</a>(2), capsicum(4), procdesc(4)</p> <h2>HISTORY</h2>
<p>The <code>pdfork</code>(), <code>pdgetpid</code>(), and <code>pdkill</code>() system calls first appeared in FreeBSD 9.0.</p>
<p>Support for process descriptors mode was developed as part of the TrustedBSD Project.</p> <h2>AUTHORS</h2>
<p>These functions and the capability facility were created by Robert N. M. Watson &lt;<a href="mailto:rwatson@FreeBSD.org">rwatson@FreeBSD.org</a>&gt; and Jonathan Anderson &lt;<a href="mailto:jonathan@FreeBSD.org">jonathan@FreeBSD.org</a>&gt; at the University of Cambridge Computer Laboratory with support from a grant from Google, Inc.</p>

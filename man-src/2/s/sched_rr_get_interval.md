---

title: "sched_rr_get_interval(2)"
name: "sched_rr_get_interval"
section: "2"
letter: "s"
url: "/docs/linux/man/2-sched_rr_get_interval/"
description: "sched_rr_get_interval – get the SCHED_RR interval for the named process"
---

<p>sched_rr_get_interval – get the SCHED_RR interval for the named process</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sched.h&gt;
int sched_rr_get_interval(pid_t pid, struct timespec *tp);</code></pre><h2>DESCRIPTION</h2>
<p><b>sched_rr_get_interval</b>() writes into the <b><a href="/docs/linux/man/3-timespec/">timespec</a></b>(3) structure pointed to by <i>tp</i> the round-robin time quantum for the process identified by <i>pid</i>. The specified process should be running under the <b>SCHED_RR</b> scheduling policy.</p>
<p>If <i>pid</i> is zero, the time quantum for the calling process is written into <i>*tp</i>.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>sched_rr_get_interval</b>() returns 0. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd>Problem with copying information to user space.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>Invalid <i>pid</i>.</dd> 
<dt><b>ENOSYS</b></dt> 
<dd>The system call is not yet implemented (only on rather old kernels).</dd> 
<dt><b>ESRCH</b></dt> 
<dd>Could not find a process with the ID <i>pid</i>.</dd>
</dl> <h2>VERSIONS</h2> <h3>Linux</h3>
<p>Linux 3.9 added a new mechanism for adjusting (and viewing) the <b>SCHED_RR</b> quantum: the <i>/proc/sys/kernel/sched_rr_timeslice_ms</i> file exposes the quantum as a millisecond value, whose default is 100. Writing 0 to this file resets the quantum to the default value.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p> <h3>Linux</h3>
<p>POSIX does not specify any mechanism for controlling the size of the round-robin time quantum. Older Linux kernels provide a (nonportable) method of doing this. The quantum can be controlled by adjusting the process's nice value (see <b><a href="/docs/linux/man/2-setpriority/">setpriority</a></b>(2)). Assigning a negative (i.e., high) nice value results in a longer quantum; assigning a positive (i.e., low) nice value results in a shorter quantum. The default quantum is 0.1 seconds; the degree to which changing the nice value affects the quantum has varied somewhat across kernel versions. This method of adjusting the quantum was removed starting with Linux 2.6.24.</p> <h2>NOTES</h2>
<p>POSIX systems on which <b>sched_rr_get_interval</b>() is available define <b>_POSIX_PRIORITY_SCHEDULING</b> in <i>&lt;unistd.h&gt;</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-timespec/">timespec</a></b>(3), <b><a href="/docs/linux/man/7-sched/">sched</a></b>(7)</p>

---

title: "setpriority(2)"
name: "setpriority"
section: "2"
letter: "s"
url: "/docs/linux/man/2-setpriority/"
description: "getpriority, setpriority – get/set program scheduling priority"
---

<p>getpriority, setpriority – get/set program scheduling priority</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/resource.h&gt;
int getpriority(int which, id_t who);
int setpriority(int which, id_t who, int prio);</code></pre><h2>DESCRIPTION</h2>
<p>The scheduling priority of the process, process group, or user, as indicated by <i>which</i> and <i>who</i> is obtained with the <b>getpriority</b>() call and set with the <b>setpriority</b>() call. The process attribute dealt with by these system calls is the same attribute (also known as the &quot;nice&quot; value) that is dealt with by <b><a href="/docs/linux/man/2-nice/">nice</a></b>(2).</p>
<p>The value <i>which</i> is one of <b>PRIO_PROCESS</b>, <b>PRIO_PGRP</b>, or <b>PRIO_USER</b>, and <i>who</i> is interpreted relative to <i>which</i> (a process identifier for <b>PRIO_PROCESS</b>, process group identifier for <b>PRIO_PGRP</b>, and a user ID for <b>PRIO_USER</b>). A zero value for <i>who</i> denotes (respectively) the calling process, the process group of the calling process, or the real user ID of the calling process.</p>
<p>The <i>prio</i> argument is a value in the range -20 to 19 (but see NOTES below), with -20 being the highest priority and 19 being the lowest priority. Attempts to set a priority outside this range are silently clamped to the range. The default priority is 0; lower values give a process a higher scheduling priority.</p>
<p>The <b>getpriority</b>() call returns the highest priority (lowest numerical value) enjoyed by any of the specified processes. The <b>setpriority</b>() call sets the priorities of all of the specified processes to the specified value.</p>
<p>Traditionally, only a privileged process could lower the nice value (i.e., set a higher priority). However, since Linux 2.6.12, an unprivileged process can decrease the nice value of a target process that has a suitable <b>RLIMIT_NICE</b> soft limit; see <b><a href="/docs/linux/man/2-getrlimit/">getrlimit</a></b>(2) for details.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>getpriority</b>() returns the calling thread's nice value, which may be a negative number. On error, it returns -1 and sets <i>errno</i> to indicate the error.</p>
<p>Since a successful call to <b>getpriority</b>() can legitimately return the value -1, it is necessary to clear <i>errno</i> prior to the call, then check <i>errno</i> afterward to determine if -1 is an error or a legitimate value.</p>
<p><b>setpriority</b>() returns 0 on success. On failure, it returns -1 and sets <i>errno</i> to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>The caller attempted to set a lower nice value (i.e., a higher process priority), but did not have the required privilege (on Linux: did not have the <b>CAP_SYS_NICE</b> capability).</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>which</i> was not one of <b>PRIO_PROCESS</b>, <b>PRIO_PGRP</b>, or <b>PRIO_USER</b>.</dd> 
<dt><b>EPERM</b></dt> 
<dd>A process was located, but its effective user ID did not match either the effective or the real user ID of the caller, and was not privileged (on Linux: did not have the <b>CAP_SYS_NICE</b> capability). But see HISTORY below.</dd> 
<dt><b>ESRCH</b></dt> 
<dd>No process was located using the <i>which</i> and <i>who</i> values specified.</dd>
</dl> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>4.2BSD, SVr4, SUSv1, POSIX.1-2001 XSI.</p>
<p>The details on the condition for <b>EPERM</b> depend on the system. The above description is what POSIX.1-2001 says, and seems to be followed on all System V-like systems. Linux kernels before Linux 2.6.12 required the real or effective user ID of the caller to match the real user of the process <i>who</i> (instead of its effective user ID). Linux 2.6.12 and later require the effective user ID of the caller to match the real or effective user ID of the process <i>who</i>. All BSD-like systems (SunOS 4.1.3, Ultrix 4.2, 4.3BSD, FreeBSD 4.3, OpenBSD-2.5, ...) behave in the same manner as Linux 2.6.12 and later.</p> <h2>NOTES</h2>
<p>For further details on the nice value, see <b><a href="/docs/linux/man/7-sched/">sched</a></b>(7).</p>
<p><i>Note</i>: the addition of the &quot;autogroup&quot; feature in Linux 2.6.38 means that the nice value no longer has its traditional effect in many circumstances. For details, see <b><a href="/docs/linux/man/7-sched/">sched</a></b>(7).</p>
<p>A child created by <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) inherits its parent's nice value. The nice value is preserved across <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2).</p> <h3>C library/kernel differences</h3>
<p>The getpriority system call returns nice values translated to the range 40..1, since a negative return value would be interpreted as an error. The glibc wrapper function for <b>getpriority</b>() translates the value back according to the formula <i>unice = 20 - knice</i> (thus, the 40..1 range returned by the kernel corresponds to the range -20..19 as seen by user space).</p> <h2>BUGS</h2>
<p>According to POSIX, the nice value is a per-process setting. However, under the current Linux/NPTL implementation of POSIX threads, the nice value is a per-thread attribute: different threads in the same process can have different nice values. Portable applications should avoid relying on the Linux behavior, which may be made standards conformant in the future.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-nice/">nice</a></b>(1), <b><a href="/docs/linux/man/1-renice/">renice</a></b>(1), <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7), <b><a href="/docs/linux/man/7-sched/">sched</a></b>(7)</p>
<p><i>Documentation/scheduler/sched-nice-design.rst</i> in the Linux kernel source tree (since Linux 2.6.23)</p>

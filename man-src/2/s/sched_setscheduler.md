---

title: "sched_setscheduler(2)"
name: "sched_setscheduler"
section: "2"
letter: "s"
url: "/docs/linux/man/2-sched_setscheduler/"
description: "sched_setscheduler, sched_getscheduler – set and get scheduling policy/parameters"
---

<p>sched_setscheduler, sched_getscheduler – set and get scheduling policy/parameters</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sched.h&gt;
int sched_setscheduler(pid_t pid, int policy,
                       const struct sched_param *param);
int sched_getscheduler(pid_t pid);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>sched_setscheduler</b>() system call sets both the scheduling policy and parameters for the thread whose ID is specified in <i>pid</i>. If <i>pid</i> equals zero, the scheduling policy and parameters of the calling thread will be set.</p>
<p>The scheduling parameters are specified in the <i>param</i> argument, which is a pointer to a structure of the following form:</p>

<pre>struct sched_param {
    ...
    int sched_priority;
    ...
};
</pre><p>In the current implementation, the structure contains only one field, <i>sched_priority</i>. The interpretation of <i>param</i> depends on the selected policy.</p>
<p>Currently, Linux supports the following &quot;normal&quot; (i.e., non-real-time) scheduling policies as values that may be specified in <i>policy</i>:</p>
<dl> 
<dt><b>SCHED_OTHER</b></dt> 
<dd>the standard round-robin time-sharing policy;</dd> 
<dt><b>SCHED_BATCH</b></dt> 
<dd>for &quot;batch&quot; style execution of processes; and</dd> 
<dt><b>SCHED_IDLE</b></dt> 
<dd>for running <i>very</i> low priority background jobs.</dd>
</dl>
<p>For each of the above policies, <i>param-&gt;sched_priority</i> must be 0.</p>
<p>Various &quot;real-time&quot; policies are also supported, for special time-critical applications that need precise control over the way in which runnable threads are selected for execution. For the rules governing when a process may use these policies, see <b><a href="/docs/linux/man/7-sched/">sched</a></b>(7). The real-time policies that may be specified in <i>policy</i> are:</p>
<dl> 
<dt><b>SCHED_FIFO</b></dt> 
<dd>a first-in, first-out policy; and</dd> 
<dt><b>SCHED_RR</b></dt> 
<dd>a round-robin policy.</dd>
</dl>
<p>For each of the above policies, <i>param-&gt;sched_priority</i> specifies a scheduling priority for the thread. This is a number in the range returned by calling <b><a href="/docs/linux/man/2-sched_get_priority_min/">sched_get_priority_min</a></b>(2) and <b><a href="/docs/linux/man/2-sched_get_priority_max/">sched_get_priority_max</a></b>(2) with the specified <i>policy</i>. On Linux, these system calls return, respectively, 1 and 99.</p>
<p>Since Linux 2.6.32, the <b>SCHED_RESET_ON_FORK</b> flag can be ORed in <i>policy</i> when calling <b>sched_setscheduler</b>(). As a result of including this flag, children created by <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) do not inherit privileged scheduling policies. See <b><a href="/docs/linux/man/7-sched/">sched</a></b>(7) for details.</p>
<p><b>sched_getscheduler</b>() returns the current scheduling policy of the thread identified by <i>pid</i>. If <i>pid</i> equals zero, the policy of the calling thread will be retrieved.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>sched_setscheduler</b>() returns zero. On success, <b>sched_getscheduler</b>() returns the policy for the thread (a nonnegative integer). On error, both calls return -1, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>Invalid arguments: <i>pid</i> is negative or <i>param</i> is NULL.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>(<b>sched_setscheduler</b>()) <i>policy</i> is not one of the recognized policies.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>(<b>sched_setscheduler</b>()) <i>param</i> does not make sense for the specified <i>policy</i>.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The calling thread does not have appropriate privileges.</dd> 
<dt><b>ESRCH</b></dt> 
<dd>The thread whose ID is <i>pid</i> could not be found.</dd>
</dl> <h2>VERSIONS</h2>
<p>POSIX.1 does not detail the permissions that an unprivileged thread requires in order to call <b>sched_setscheduler</b>(), and details vary across systems. For example, the Solaris 7 manual page says that the real or effective user ID of the caller must match the real user ID or the save set-user-ID of the target.</p>
<p>The scheduling policy and parameters are in fact per-thread attributes on Linux. The value returned from a call to <b><a href="/docs/linux/man/2-gettid/">gettid</a></b>(2) can be passed in the argument <i>pid</i>. Specifying <i>pid</i> as 0 will operate on the attributes of the calling thread, and passing the value returned from a call to <b><a href="/docs/linux/man/2-getpid/">getpid</a></b>(2) will operate on the attributes of the main thread of the thread group. (If you are using the POSIX threads API, then use <b><a href="/docs/linux/man/3-pthread_setschedparam/">pthread_setschedparam</a></b>(3), <b><a href="/docs/linux/man/3-pthread_getschedparam/">pthread_getschedparam</a></b>(3), and <b><a href="/docs/linux/man/3-pthread_setschedprio/">pthread_setschedprio</a></b>(3), instead of the <b>sched_*</b>(2) system calls.)</p> <h2>STANDARDS</h2>
<p>POSIX.1-2024 (but see BUGS below).</p>
<p><b>SCHED_BATCH</b> and <b>SCHED_IDLE</b> are Linux-specific.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p> <h2>NOTES</h2>
<p>Further details of the semantics of all of the above &quot;normal&quot; and &quot;real-time&quot; scheduling policies can be found in the <b><a href="/docs/linux/man/7-sched/">sched</a></b>(7) manual page. That page also describes an additional policy, <b>SCHED_DEADLINE</b>, which is settable only via <b><a href="/docs/linux/man/2-sched_setattr/">sched_setattr</a></b>(2).</p>
<p>POSIX systems on which <b>sched_setscheduler</b>() and <b>sched_getscheduler</b>() are available define <b>_POSIX_PRIORITY_SCHEDULING</b> in <i>&lt;unistd.h&gt;</i>.</p> <h2>BUGS</h2>
<p>POSIX.1 says that on success, <b>sched_setscheduler</b>() should return the previous scheduling policy. Linux <b>sched_setscheduler</b>() does not conform to this requirement, since it always returns 0 on success.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-chrt/">chrt</a></b>(1), <b><a href="/docs/linux/man/2-nice/">nice</a></b>(2), <b><a href="/docs/linux/man/2-sched_get_priority_max/">sched_get_priority_max</a></b>(2), <b><a href="/docs/linux/man/2-sched_get_priority_min/">sched_get_priority_min</a></b>(2), <b><a href="/docs/linux/man/2-sched_getaffinity/">sched_getaffinity</a></b>(2), <b><a href="/docs/linux/man/2-sched_getattr/">sched_getattr</a></b>(2), <b><a href="/docs/linux/man/2-sched_getparam/">sched_getparam</a></b>(2), <b><a href="/docs/linux/man/2-sched_rr_get_interval/">sched_rr_get_interval</a></b>(2), <b><a href="/docs/linux/man/2-sched_setaffinity/">sched_setaffinity</a></b>(2), <b><a href="/docs/linux/man/2-sched_setattr/">sched_setattr</a></b>(2), <b><a href="/docs/linux/man/2-sched_setparam/">sched_setparam</a></b>(2), <b><a href="/docs/linux/man/2-sched_yield/">sched_yield</a></b>(2), <b><a href="/docs/linux/man/2-setpriority/">setpriority</a></b>(2), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7), <b><a href="/docs/linux/man/7-cpuset/">cpuset</a></b>(7), <b><a href="/docs/linux/man/7-sched/">sched</a></b>(7)</p>

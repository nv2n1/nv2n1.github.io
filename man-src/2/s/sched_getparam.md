---

title: "sched_getparam(2)"
name: "sched_getparam"
section: "2"
letter: "s"
url: "/docs/linux/man/2-sched_getparam/"
description: "sched_setparam, sched_getparam – set and get scheduling parameters"
---

<p>sched_setparam, sched_getparam – set and get scheduling parameters</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sched.h&gt;
int sched_setparam(pid_t pid, const struct sched_param *param);
int sched_getparam(pid_t pid, struct sched_param *param);
struct sched_param {
    ...
    int sched_priority;
    ...
};</code></pre><h2>DESCRIPTION</h2>
<p><b>sched_setparam</b>() sets the scheduling parameters associated with the scheduling policy for the thread whose thread ID is specified in <i>pid</i>. If <i>pid</i> is zero, then the parameters of the calling thread are set. The interpretation of the argument <i>param</i> depends on the scheduling policy of the thread identified by <i>pid</i>. See <b><a href="/docs/linux/man/7-sched/">sched</a></b>(7) for a description of the scheduling policies supported under Linux.</p>
<p><b>sched_getparam</b>() retrieves the scheduling parameters for the thread identified by <i>pid</i>. If <i>pid</i> is zero, then the parameters of the calling thread are retrieved.</p>
<p><b>sched_setparam</b>() checks the validity of <i>param</i> for the scheduling policy of the thread. The value <i>param-&gt;sched_priority</i> must lie within the range given by <b><a href="/docs/linux/man/2-sched_get_priority_min/">sched_get_priority_min</a></b>(2) and <b><a href="/docs/linux/man/2-sched_get_priority_max/">sched_get_priority_max</a></b>(2).</p>
<p>For a discussion of the privileges and resource limits related to scheduling priority and policy, see <b><a href="/docs/linux/man/7-sched/">sched</a></b>(7).</p>
<p>POSIX systems on which <b>sched_setparam</b>() and <b>sched_getparam</b>() are available define <b>_POSIX_PRIORITY_SCHEDULING</b> in <i>&lt;unistd.h&gt;</i>.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>sched_setparam</b>() and <b>sched_getparam</b>() return 0. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>Invalid arguments: <i>param</i> is NULL or <i>pid</i> is negative</dd> 
<dt><b>EINVAL</b></dt> 
<dd>(<b>sched_setparam</b>()) The argument <i>param</i> does not make sense for the current scheduling policy.</dd> 
<dt><b>EPERM</b></dt> 
<dd>(<b>sched_setparam</b>()) The caller does not have appropriate privileges (Linux: does not have the <b>CAP_SYS_NICE</b> capability).</dd> 
<dt><b>ESRCH</b></dt> 
<dd>The thread whose ID is <i>pid</i> could not be found.</dd>
</dl> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-getpriority/">getpriority</a></b>(2), <b><a href="/docs/linux/man/2-gettid/">gettid</a></b>(2), <b><a href="/docs/linux/man/2-nice/">nice</a></b>(2), <b><a href="/docs/linux/man/2-sched_get_priority_max/">sched_get_priority_max</a></b>(2), <b><a href="/docs/linux/man/2-sched_get_priority_min/">sched_get_priority_min</a></b>(2), <b><a href="/docs/linux/man/2-sched_getaffinity/">sched_getaffinity</a></b>(2), <b><a href="/docs/linux/man/2-sched_getscheduler/">sched_getscheduler</a></b>(2), <b><a href="/docs/linux/man/2-sched_setaffinity/">sched_setaffinity</a></b>(2), <b><a href="/docs/linux/man/2-sched_setattr/">sched_setattr</a></b>(2), <b><a href="/docs/linux/man/2-sched_setscheduler/">sched_setscheduler</a></b>(2), <b><a href="/docs/linux/man/2-setpriority/">setpriority</a></b>(2), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7), <b><a href="/docs/linux/man/7-sched/">sched</a></b>(7)</p>

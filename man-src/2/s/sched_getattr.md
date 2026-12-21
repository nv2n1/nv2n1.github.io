---

title: "sched_getattr(2)"
name: "sched_getattr"
section: "2"
letter: "s"
url: "/docs/linux/man/2-sched_getattr/"
description: "sched_setattr, sched_getattr – set and get scheduling policy and attributes"
---

<p>sched_setattr, sched_getattr – set and get scheduling policy and attributes</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sched.h&gt;            /* Definition of SCHED_* constants */
#include &lt;sys/syscall.h&gt;      /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
int syscall(SYS_sched_setattr, pid_t pid, struct sched_attr *attr,
            unsigned int flags);
int syscall(SYS_sched_getattr, pid_t pid, struct sched_attr *attr,
            unsigned int size, unsigned int flags);</code></pre><p>Note: glibc provides no wrappers for these system calls, necessitating the use of <a href="/docs/linux/man/2-syscall/">syscall</a>(2).</p><h2>DESCRIPTION</h2> <h3>sched_setattr()</h3>
<p>The <b>sched_setattr</b>() system call sets the scheduling policy and associated attributes for the thread whose ID is specified in <i>pid</i>. If <i>pid</i> equals zero, the scheduling policy and attributes of the calling thread will be set.</p>
<p>Currently, Linux supports the following &quot;normal&quot; (i.e., non-real-time) scheduling policies as values that may be specified in <i>policy</i>:</p>
<dl> 
<dt><b>SCHED_OTHER</b></dt> 
<dd>the standard round-robin time-sharing policy;</dd> 
<dt><b>SCHED_BATCH</b></dt> 
<dd>for &quot;batch&quot; style execution of processes; and</dd> 
<dt><b>SCHED_IDLE</b></dt> 
<dd>for running <i>very</i> low priority background jobs.</dd>
</dl>
<p>Various &quot;real-time&quot; policies are also supported, for special time-critical applications that need precise control over the way in which runnable threads are selected for execution. For the rules governing when a process may use these policies, see <b><a href="/docs/linux/man/7-sched/">sched</a></b>(7). The real-time policies that may be specified in <i>policy</i> are:</p>
<dl> 
<dt><b>SCHED_FIFO</b></dt> 
<dd>a first-in, first-out policy; and</dd> 
<dt><b>SCHED_RR</b></dt> 
<dd>a round-robin policy.</dd>
</dl>
<p>Linux also provides the following policy:</p>
<dl> 
<dt><b>SCHED_DEADLINE</b></dt> 
<dd>a deadline scheduling policy; see <b><a href="/docs/linux/man/7-sched/">sched</a></b>(7) for details.</dd>
</dl>
<p>The <i>attr</i> argument is a pointer to a structure that defines the new scheduling policy and attributes for the specified thread. This structure has the following form:</p>

<pre>struct sched_attr {
    u32 size;              /* Size of this structure */
    u32 sched_policy;      /* Policy (SCHED_*) */
    u64 sched_flags;       /* Flags */
    s32 sched_nice;        /* Nice value (SCHED_OTHER,
                              SCHED_BATCH) */
    u32 sched_priority;    /* Static priority (SCHED_FIFO,
                              SCHED_RR) */
    /* For SCHED_DEADLINE */
    u64 sched_runtime;
    u64 sched_deadline;
    u64 sched_period;
    /* Utilization hints */
    u32 sched_util_min;
    u32 sched_util_max;
};
</pre><p>The fields of the <i>sched_attr</i> structure are as follows:</p>
<dl> 
<dt><b>size</b></dt> 
<dd>This field should be set to the size of the structure in bytes, as in <i>sizeof(struct sched_attr)</i>. If the provided structure is smaller than the kernel structure, any additional fields are assumed to be '0'. If the provided structure is larger than the kernel structure, the kernel verifies that all additional fields are 0; if they are not, <b>sched_setattr</b>() fails with the error <b>E2BIG</b> and updates <i>size</i> to contain the size of the kernel structure.</dd>
<dd>The above behavior when the size of the user-space <i>sched_attr</i> structure does not match the size of the kernel structure allows for future extensibility of the interface. Malformed applications that pass oversize structures won't break in the future if the size of the kernel <i>sched_attr</i> structure is increased. In the future, it could also allow applications that know about a larger user-space <i>sched_attr</i> structure to determine whether they are running on an older kernel that does not support the larger structure.</dd></dl>
<dl> 
<dt><i>sched_policy</i></dt> 
<dd>This field specifies the scheduling policy, as one of the <b>SCHED_*</b> values listed above.</dd> 
<dt><i>sched_flags</i></dt> 
<dd>This field contains zero or more of the following flags that are ORed together to control scheduling behavior:</dd>
</dl> <dl> 
<dt><b>SCHED_FLAG_RESET_ON_FORK</b></dt> 
<dd>Children created by <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) do not inherit privileged scheduling policies. See <b><a href="/docs/linux/man/7-sched/">sched</a></b>(7) for details.</dd> 
<dt><b>SCHED_FLAG_RECLAIM</b> (since Linux 4.13)</dt> 
<dd>This flag allows a <b>SCHED_DEADLINE</b> thread to reclaim bandwidth unused by other real-time threads.</dd> 
<dt><b>SCHED_FLAG_DL_OVERRUN</b> (since Linux 4.16)</dt> 
<dd>This flag allows an application to get informed about run-time overruns in <b>SCHED_DEADLINE</b> threads. Such overruns may be caused by (for example) coarse execution time accounting or incorrect parameter assignment. Notification takes the form of a <b>SIGXCPU</b> signal which is generated on each overrun.</dd>
<dd>This <b>SIGXCPU</b> signal is <i>process-directed</i> (see <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7)) rather than thread-directed. This is probably a bug. On the one hand, <b>sched_setattr</b>() is being used to set a per-thread attribute. On the other hand, if the process-directed signal is delivered to a thread inside the process other than the one that had a run-time overrun, the application has no way of knowing which thread overran.</dd></dl>
<dl> 
<dt><b>SCHED_FLAG_UTIL_CLAMP_MIN</b></dt> 
 
<dt><b>SCHED_FLAG_UTIL_CLAMP_MAX</b> (both since Linux 5.3)</dt> 
<dd>These flags indicate that the <i>sched_util_min</i> or <i>sched_util_max</i> fields, respectively, are present, representing the expected minimum and maximum utilization of the thread.</dd>
<dd>The utilization attributes provide the scheduler with boundaries within which it should schedule the thread, potentially informing its decisions regarding task placement and frequency selection.</dd></dl> <dl> 
<dt><i>sched_nice</i></dt> 
<dd>This field specifies the nice value to be set when specifying <i>sched_policy</i> as <b>SCHED_OTHER</b> or <b>SCHED_BATCH</b>. The nice value is a number in the range -20 (high priority) to +19 (low priority); see <b><a href="/docs/linux/man/7-sched/">sched</a></b>(7).</dd> 
<dt><i>sched_priority</i></dt> 
<dd>This field specifies the static priority to be set when specifying <i>sched_policy</i> as <b>SCHED_FIFO</b> or <b>SCHED_RR</b>. The allowed range of priorities for these policies can be determined using <b><a href="/docs/linux/man/2-sched_get_priority_min/">sched_get_priority_min</a></b>(2) and <b><a href="/docs/linux/man/2-sched_get_priority_max/">sched_get_priority_max</a></b>(2). For other policies, this field must be specified as 0.</dd> 
<dt><i>sched_runtime</i></dt> 
<dd>This field specifies the &quot;Runtime&quot; parameter for deadline scheduling. The value is expressed in nanoseconds. This field, and the next two fields, are used only for <b>SCHED_DEADLINE</b> scheduling; for further details, see <b><a href="/docs/linux/man/7-sched/">sched</a></b>(7).</dd> 
<dt><i>sched_deadline</i></dt> 
<dd>This field specifies the &quot;Deadline&quot; parameter for deadline scheduling. The value is expressed in nanoseconds.</dd> 
<dt><i>sched_period</i></dt> 
<dd>This field specifies the &quot;Period&quot; parameter for deadline scheduling. The value is expressed in nanoseconds.</dd> 
<dt><i>sched_util_min</i></dt> 
 
<dt><i>sched_util_max</i> (both since Linux 5.3)</dt> 
<dd>These fields specify the expected minimum and maximum utilization, respectively. They are ignored unless their corresponding <b>SCHED_FLAG_UTIL_CLAMP_MIN</b> or <b>SCHED_FLAG_UTIL_CLAMP_MAX</b> is set in <i>sched_flags</i>.</dd>
<dd>Utilization is a value in the range [0, 1024], representing the percentage of CPU time used by a task when running at the maximum frequency on the highest capacity CPU of the system. This is a fixed point representation, where 1024 corresponds to 100%, and 0 corresponds to 0%. For example, a 20% utilization task is a task running for 2ms every 10ms at maximum frequency and is represented by a utilization value of <i>0.2 * 1024 = 205</i>.</dd> 
 
<dd>A task with a minimum utilization value larger than 0 is more likely scheduled on a CPU with a capacity big enough to fit the specified value. A task with a maximum utilization value smaller than 1024 is more likely scheduled on a CPU with no more capacity than the specified value.</dd> 
 
<dd>A task utilization boundary can be reset by setting its field to <b>UINT32_MAX</b> (since Linux 5.11).</dd></dl>
<p>The <i>flags</i> argument is provided to allow for future extensions to the interface; in the current implementation it must be specified as 0.</p> <h3>sched_getattr()</h3>
<p>The <b>sched_getattr</b>() system call fetches the scheduling policy and the associated attributes for the thread whose ID is specified in <i>pid</i>. If <i>pid</i> equals zero, the scheduling policy and attributes of the calling thread will be retrieved.</p>
<p>The <i>size</i> argument should be set to the size of the <i>sched_attr</i> structure as known to user space. The value must be at least as large as the size of the initially published <i>sched_attr</i> structure, or the call fails with the error <b>EINVAL</b>.</p>
<p>The retrieved scheduling attributes are placed in the fields of the <i>sched_attr</i> structure pointed to by <i>attr</i>. The kernel sets <i>attr.size</i> to the size of its <i>sched_attr</i> structure.</p>
<p>If the caller-provided <i>attr</i> buffer is larger than the kernel's <i>sched_attr</i> structure, the additional bytes in the user-space structure are not touched. If the caller-provided structure is smaller than the kernel <i>sched_attr</i> structure, the kernel will silently not return any values which would be stored outside the provided space. As with <b>sched_setattr</b>(), these semantics allow for future extensibility of the interface.</p>
<p>The <i>flags</i> argument is provided to allow for future extensions to the interface; in the current implementation it must be specified as 0.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>sched_setattr</b>() and <b>sched_getattr</b>() return 0. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p><b>sched_getattr</b>() and <b>sched_setattr</b>() can both fail for the following reasons:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>attr</i> is NULL; or <i>pid</i> is negative; or <i>flags</i> is not zero.</dd> 
<dt><b>ESRCH</b></dt> 
<dd>The thread whose ID is <i>pid</i> could not be found.</dd>
</dl>
<p>In addition, <b>sched_getattr</b>() can fail for the following reasons:</p>
<dl> 
<dt><b>E2BIG</b></dt> 
<dd>The buffer specified by <i>size</i> and <i>attr</i> is too small.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>size</i> is invalid; that is, it is smaller than the initial version of the <i>sched_attr</i> structure (48 bytes) or larger than the system page size.</dd>
</dl>
<p>In addition, <b>sched_setattr</b>() can fail for the following reasons:</p>
<dl> 
<dt><b>E2BIG</b></dt> 
<dd>The buffer specified by <i>size</i> and <i>attr</i> is larger than the kernel structure, and one or more of the excess bytes is nonzero.</dd> 
<dt><b>EBUSY</b></dt> 
<dd><b>SCHED_DEADLINE</b> admission control failure, see <b><a href="/docs/linux/man/7-sched/">sched</a></b>(7).</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>attr.sched_policy</i> is not one of the recognized policies.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>attr.sched_flags</i> contains a flag other than <b>SCHED_FLAG_RESET_ON_FORK</b>.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>attr.sched_priority</i> is invalid.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>attr.sched_policy</i> is <b>SCHED_DEADLINE</b>, and the deadline scheduling parameters in <i>attr</i> are invalid.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>attr.sched_flags</i> contains <b>SCHED_FLAG_UTIL_CLAMP_MIN</b> or <b>SCHED_FLAG_UTIL_CLAMP_MAX</b>, and <i>attr.sched_util_min</i> or <i>attr.sched_util_max</i> are out of bounds.</dd> 
<dt><b>EOPNOTSUPP</b></dt> 
<dd><b>SCHED_FLAG_UTIL_CLAMP</b> was provided, but the kernel was not built with <b>CONFIG_UCLAMP_TASK</b> support.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The caller does not have appropriate privileges.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The CPU affinity mask of the thread specified by <i>pid</i> does not include all CPUs in the system (see <b><a href="/docs/linux/man/2-sched_setaffinity/">sched_setaffinity</a></b>(2)).</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 3.14.</p> <h2>NOTES</h2>
<p>glibc does not provide wrappers for these system calls; call them using <b><a href="/docs/linux/man/2-syscall/">syscall</a></b>(2).</p>
<p><b>sched_setattr</b>() provides a superset of the functionality of <b><a href="/docs/linux/man/2-sched_setscheduler/">sched_setscheduler</a></b>(2), <b><a href="/docs/linux/man/2-sched_setparam/">sched_setparam</a></b>(2), <b><a href="/docs/linux/man/2-nice/">nice</a></b>(2), and (other than the ability to set the priority of all processes belonging to a specified user or all processes in a specified group) <b><a href="/docs/linux/man/2-setpriority/">setpriority</a></b>(2). Analogously, <b>sched_getattr</b>() provides a superset of the functionality of <b><a href="/docs/linux/man/2-sched_getscheduler/">sched_getscheduler</a></b>(2), <b><a href="/docs/linux/man/2-sched_getparam/">sched_getparam</a></b>(2), and (partially) <b><a href="/docs/linux/man/2-getpriority/">getpriority</a></b>(2).</p> <h2>BUGS</h2>
<p>In Linux versions up to 3.15, <b>sched_setattr</b>() failed with the error <b>EFAULT</b> instead of <b>E2BIG</b> for the case described in ERRORS.</p>
<p>Up to Linux 5.3, <b>sched_getattr</b>() failed with the error <b>EFBIG</b> if the in-kernel <i>sched_attr</i> structure was larger than the <i>size</i> passed by user space.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-chrt/">chrt</a></b>(1), <b><a href="/docs/linux/man/2-nice/">nice</a></b>(2), <b><a href="/docs/linux/man/2-sched_get_priority_max/">sched_get_priority_max</a></b>(2), <b><a href="/docs/linux/man/2-sched_get_priority_min/">sched_get_priority_min</a></b>(2), <b><a href="/docs/linux/man/2-sched_getaffinity/">sched_getaffinity</a></b>(2), <b><a href="/docs/linux/man/2-sched_getparam/">sched_getparam</a></b>(2), <b><a href="/docs/linux/man/2-sched_getscheduler/">sched_getscheduler</a></b>(2), <b><a href="/docs/linux/man/2-sched_rr_get_interval/">sched_rr_get_interval</a></b>(2), <b><a href="/docs/linux/man/2-sched_setaffinity/">sched_setaffinity</a></b>(2), <b><a href="/docs/linux/man/2-sched_setparam/">sched_setparam</a></b>(2), <b><a href="/docs/linux/man/2-sched_setscheduler/">sched_setscheduler</a></b>(2), <b><a href="/docs/linux/man/2-sched_yield/">sched_yield</a></b>(2), <b><a href="/docs/linux/man/2-setpriority/">setpriority</a></b>(2), <b><a href="/docs/linux/man/3-pthread_getschedparam/">pthread_getschedparam</a></b>(3), <b><a href="/docs/linux/man/3-pthread_setschedparam/">pthread_setschedparam</a></b>(3), <b><a href="/docs/linux/man/3-pthread_setschedprio/">pthread_setschedprio</a></b>(3), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7), <b><a href="/docs/linux/man/7-cpuset/">cpuset</a></b>(7), <b><a href="/docs/linux/man/7-sched/">sched</a></b>(7)</p>

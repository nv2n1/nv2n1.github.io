---

title: "ugetrlimit(2)"
name: "ugetrlimit"
section: "2"
letter: "u"
url: "/docs/linux/man/2-ugetrlimit/"
description: "getrlimit, setrlimit, prlimit – get/set resource limits"
---

<p>getrlimit, setrlimit, prlimit – get/set resource limits</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/resource.h&gt;
int getrlimit(int resource, struct rlimit *rlim);
int setrlimit(int resource, const struct rlimit *rlim);
int prlimit(pid_t pid, int resource,
            const struct rlimit *_Nullable new_limit,
            struct rlimit *_Nullable old_limit);

struct rlimit {
    rlim_t  rlim_cur;  /* Soft limit */
    rlim_t  rlim_max;  /* Hard limit (ceiling for rlim_cur) */
};
typedef /* ... */  rlim_t;  /* Unsigned integer type */</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>prlimit():</p><pre><code>    _GNU_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>getrlimit</b>() and <b>setrlimit</b>() system calls get and set resource limits. Each resource has an associated soft and hard limit, as defined by the <i>rlimit</i> structure.</p>
<p>The soft limit is the value that the kernel enforces for the corresponding resource. The hard limit acts as a ceiling for the soft limit: an unprivileged process may set only its soft limit to a value in the range from 0 up to the hard limit, and (irreversibly) lower its hard limit. A privileged process (under Linux: one with the <b>CAP_SYS_RESOURCE</b> capability in the initial user namespace) may make arbitrary changes to either limit value.</p>
<p>The value <b>RLIM_INFINITY</b> denotes no limit on a resource (both in the structure returned by <b>getrlimit</b>() and in the structure passed to <b>setrlimit</b>()).</p>
<p>The <i>resource</i> argument must be one of:</p>
<dl> 
<dt><b>RLIMIT_AS</b></dt> 
<dd>This is the maximum size of the process's virtual memory (address space). The limit is specified in bytes, and is rounded down to the system page size. This limit affects calls to <b><a href="/docs/linux/man/2-brk/">brk</a></b>(2), <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2), and <b><a href="/docs/linux/man/2-mremap/">mremap</a></b>(2), which fail with the error <b>ENOMEM</b> upon exceeding this limit. In addition, automatic stack expansion fails (and generates a <b>SIGSEGV</b> that kills the process if no alternate stack has been made available via <b><a href="/docs/linux/man/2-sigaltstack/">sigaltstack</a></b>(2)). Since the value is a <i>long</i>, on machines with a 32-bit <i>long</i> either this limit is at most 2 GiB, or this resource is unlimited.</dd> 
<dt><b>RLIMIT_CORE</b></dt> 
<dd>This is the maximum size of a <i>core</i> file (see <b><a href="/docs/linux/man/5-core/">core</a></b>(5)) in bytes that the process may dump. When 0 no core dump files are created. When nonzero, larger dumps are truncated to this size.</dd> 
<dt><b>RLIMIT_CPU</b></dt> 
<dd>This is a limit, in seconds, on the amount of CPU time that the process can consume. When the process reaches the soft limit, it is sent a <b>SIGXCPU</b> signal. The default action for this signal is to terminate the process. However, the signal can be caught, and the handler can return control to the main program. If the process continues to consume CPU time, it will be sent <b>SIGXCPU</b> once per second until the hard limit is reached, at which time it is sent <b>SIGKILL</b>. (This latter point describes Linux behavior. Implementations vary in how they treat processes which continue to consume CPU time after reaching the soft limit. Portable applications that need to catch this signal should perform an orderly termination upon first receipt of <b>SIGXCPU</b>.)</dd> 
<dt><b>RLIMIT_DATA</b></dt> 
<dd>This is the maximum size of the process's data segment (initialized data, uninitialized data, and heap). The limit is specified in bytes, and is rounded down to the system page size. This limit affects calls to <b><a href="/docs/linux/man/2-brk/">brk</a></b>(2), <b><a href="/docs/linux/man/2-sbrk/">sbrk</a></b>(2), and (since Linux 4.7) <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2), which fail with the error <b>ENOMEM</b> upon encountering the soft limit of this resource.</dd> 
<dt><b>RLIMIT_FSIZE</b></dt> 
<dd>This is the maximum size in bytes of files that the process may create. Attempts to extend a file beyond this limit result in delivery of a <b>SIGXFSZ</b> signal. By default, this signal terminates a process, but a process can catch this signal instead, in which case the relevant system call (e.g., <b><a href="/docs/linux/man/2-write/">write</a></b>(2), <b><a href="/docs/linux/man/2-truncate/">truncate</a></b>(2)) fails with the error <b>EFBIG</b>.</dd> 
<dt><b>RLIMIT_LOCKS</b> (Linux 2.4.0 to Linux 2.4.24)</dt> 
<dd>This is a limit on the combined number of <b><a href="/docs/linux/man/2-flock/">flock</a></b>(2) locks and <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2) leases that this process may establish.</dd> 
<dt><b>RLIMIT_MEMLOCK</b></dt> 
<dd>This is the maximum number of bytes of memory that may be locked into RAM. This limit is in effect rounded down to the nearest multiple of the system page size. This limit affects <b><a href="/docs/linux/man/2-mlock/">mlock</a></b>(2), <b><a href="/docs/linux/man/2-mlockall/">mlockall</a></b>(2), and the <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2) <b>MAP_LOCKED</b> operation. Since Linux 2.6.9, it also affects the <b><a href="/docs/linux/man/2-shmctl/">shmctl</a></b>(2) <b>SHM_LOCK</b> operation, where it sets a maximum on the total bytes in shared memory segments (see <b><a href="/docs/linux/man/2-shmget/">shmget</a></b>(2)) that may be locked by the real user ID of the calling process. The <b><a href="/docs/linux/man/2-shmctl/">shmctl</a></b>(2) <b>SHM_LOCK</b> locks are accounted for separately from the per-process memory locks established by <b><a href="/docs/linux/man/2-mlock/">mlock</a></b>(2), <b><a href="/docs/linux/man/2-mlockall/">mlockall</a></b>(2), and <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2) <b>MAP_LOCKED</b>; a process can lock bytes up to this limit in each of these two categories.</dd>
<dd>Before Linux 2.6.9, this limit controlled the amount of memory that could be locked by a privileged process. Since Linux 2.6.9, no limits are placed on the amount of memory that a privileged process may lock, and this limit instead governs the amount of memory that an unprivileged process may lock.</dd></dl>
<dl> 
<dt><b>RLIMIT_MSGQUEUE</b> (since Linux 2.6.8)</dt> 
<dd>This is a limit on the number of bytes that can be allocated for POSIX message queues for the real user ID of the calling process. This limit is enforced for <b><a href="/docs/linux/man/3-mq_open/">mq_open</a></b>(3). Each message queue that the user creates counts (until it is removed) against this limit according to the formula:</dd>
<dd>Since Linux 3.5:</dd> 
 
<dd><pre>bytes = attr.mq_maxmsg * sizeof(struct msg_msg) +
        MIN(attr.mq_maxmsg, MQ_PRIO_MAX) *
              sizeof(struct posix_msg_tree_node)+
                        /* For overhead */
        attr.mq_maxmsg * attr.mq_msgsize;
                        /* For message data */
    </pre> </dd> 
 
<dd>Linux 3.4 and earlier:</dd> 
 
<dd><pre>bytes = attr.mq_maxmsg * sizeof(struct msg_msg *) +
                        /* For overhead */
        attr.mq_maxmsg * attr.mq_msgsize;
                        /* For message data */
    </pre> </dd><dd>where <i>attr</i> is the <i>mq_attr</i> structure specified as the fourth argument to <b><a href="/docs/linux/man/3-mq_open/">mq_open</a></b>(3), and the <i>msg_msg</i> and <i>posix_msg_tree_node</i> structures are kernel-internal structures.</dd> 
 
<dd>The &quot;overhead&quot; addend in the formula accounts for overhead bytes required by the implementation and ensures that the user cannot create an unlimited number of zero-length messages (such messages nevertheless each consume some system memory for bookkeeping overhead).</dd></dl>
<dl> 
<dt><b>RLIMIT_NICE</b> (since Linux 2.6.12, but see BUGS below)</dt> 
<dd>This specifies a ceiling to which the process's nice value can be raised using <b><a href="/docs/linux/man/2-setpriority/">setpriority</a></b>(2) or <b><a href="/docs/linux/man/2-nice/">nice</a></b>(2). The actual ceiling for the nice value is calculated as <i>20 - rlim_cur</i>. The useful range for this limit is thus from 1 (corresponding to a nice value of 19) to 40 (corresponding to a nice value of -20). This unusual choice of range was necessary because negative numbers cannot be specified as resource limit values, since they typically have special meanings. For example, <b>RLIM_INFINITY</b> typically is the same as -1. For more detail on the nice value, see <b><a href="/docs/linux/man/7-sched/">sched</a></b>(7).</dd> 
<dt><b>RLIMIT_NOFILE</b></dt> 
<dd>This specifies a value one greater than the maximum file descriptor number that can be opened by this process. Attempts (<b><a href="/docs/linux/man/2-open/">open</a></b>(2), <b><a href="/docs/linux/man/2-pipe/">pipe</a></b>(2), <b><a href="/docs/linux/man/2-dup/">dup</a></b>(2), etc.) to exceed this limit yield the error <b>EMFILE</b>. (Historically, this limit was named <b>RLIMIT_OFILE</b> on BSD.)</dd>
<dd>Since Linux 4.5, this limit also defines the maximum number of file descriptors that an unprivileged process (one without the <b>CAP_SYS_RESOURCE</b> capability) may have &quot;in flight&quot; to other processes, by being passed across UNIX domain sockets. This limit applies to the <b><a href="/docs/linux/man/2-sendmsg/">sendmsg</a></b>(2) system call. For further details, see <b><a href="/docs/linux/man/7-unix/">unix</a></b>(7).</dd></dl>
<dl> 
<dt><b>RLIMIT_NPROC</b></dt> 
<dd>This is a limit on the number of extant process (or, more precisely on Linux, threads) for the real user ID of the calling process. So long as the current number of processes belonging to this process's real user ID is greater than or equal to this limit, <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) fails with the error <b>EAGAIN</b>.</dd>
<dd>The <b>RLIMIT_NPROC</b> limit is not enforced for processes that have either the <b>CAP_SYS_ADMIN</b> or the <b>CAP_SYS_RESOURCE</b> capability, or run with real user ID 0.</dd></dl>
<dl> 
<dt><b>RLIMIT_RSS</b></dt> 
<dd>This is a limit (in bytes) on the process's resident set (the number of virtual pages resident in RAM). This limit has effect only in Linux 2.4.x, x &lt; 30, and there affects only calls to <b><a href="/docs/linux/man/2-madvise/">madvise</a></b>(2) specifying <b>MADV_WILLNEED</b>.</dd> 
<dt><b>RLIMIT_RTPRIO</b> (since Linux 2.6.12, but see BUGS)</dt> 
<dd>This specifies a ceiling on the real-time priority that may be set for this process using <b><a href="/docs/linux/man/2-sched_setscheduler/">sched_setscheduler</a></b>(2) and <b><a href="/docs/linux/man/2-sched_setparam/">sched_setparam</a></b>(2).</dd>
<dd>For further details on real-time scheduling policies, see <b><a href="/docs/linux/man/7-sched/">sched</a></b>(7)</dd></dl>
<dl> 
<dt><b>RLIMIT_RTTIME</b> (since Linux 2.6.25)</dt> 
<dd>This is a limit (in microseconds) on the amount of CPU time that a process scheduled under a real-time scheduling policy may consume without making a blocking system call. For the purpose of this limit, each time a process makes a blocking system call, the count of its consumed CPU time is reset to zero. The CPU time count is not reset if the process continues trying to use the CPU but is preempted, its time slice expires, or it calls <b><a href="/docs/linux/man/2-sched_yield/">sched_yield</a></b>(2).</dd>
<dd>Upon reaching the soft limit, the process is sent a <b>SIGXCPU</b> signal. If the process catches or ignores this signal and continues consuming CPU time, then <b>SIGXCPU</b> will be generated once each second until the hard limit is reached, at which point the process is sent a <b>SIGKILL</b> signal.</dd> 
 
<dd>The intended use of this limit is to stop a runaway real-time process from locking up the system.</dd> 
 
<dd>For further details on real-time scheduling policies, see <b><a href="/docs/linux/man/7-sched/">sched</a></b>(7)</dd></dl>
<dl> 
<dt><b>RLIMIT_SIGPENDING</b> (since Linux 2.6.8)</dt> 
<dd>This is a limit on the number of signals that may be queued for the real user ID of the calling process. Both standard and real-time signals are counted for the purpose of checking this limit. However, the limit is enforced only for <b><a href="/docs/linux/man/3-sigqueue/">sigqueue</a></b>(3); it is always possible to use <b><a href="/docs/linux/man/2-kill/">kill</a></b>(2) to queue one instance of any of the signals that are not already queued to the process.</dd> 
<dt><b>RLIMIT_STACK</b></dt> 
<dd>This is the maximum size of the process stack, in bytes. Upon reaching this limit, a <b>SIGSEGV</b> signal is generated. To handle this signal, a process must employ an alternate signal stack (<b><a href="/docs/linux/man/2-sigaltstack/">sigaltstack</a></b>(2)).</dd>
<dd>Since Linux 2.6.23, this limit also determines the amount of space used for the process's command-line arguments and environment variables; for details, see <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2).</dd></dl> <h3>prlimit()</h3>
<p>The Linux-specific <b>prlimit</b>() system call combines and extends the functionality of <b>setrlimit</b>() and <b>getrlimit</b>(). It can be used to both set and get the resource limits of an arbitrary process.</p>
<p>The <i>resource</i> argument has the same meaning as for <b>setrlimit</b>() and <b>getrlimit</b>().</p>
<p>If the <i>new_limit</i> argument is not NULL, then the <i>rlimit</i> structure to which it points is used to set new values for the soft and hard limits for <i>resource</i>. If the <i>old_limit</i> argument is not NULL, then a successful call to <b>prlimit</b>() places the previous soft and hard limits for <i>resource</i> in the <i>rlimit</i> structure pointed to by <i>old_limit</i>.</p>
<p>The <i>pid</i> argument specifies the ID of the process on which the call is to operate. If <i>pid</i> is 0, then the call applies to the calling process. To set or get the resources of a process other than itself, the caller must have the <b>CAP_SYS_RESOURCE</b> capability in the user namespace of the process whose resource limits are being changed, or the real, effective, and saved set user IDs of the target process must match the real user ID of the caller <i>and</i> the real, effective, and saved set group IDs of the target process must match the real group ID of the caller.</p> <h2>RETURN VALUE</h2>
<p>On success, these system calls return 0. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd>A pointer argument points to a location outside the accessible address space.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The value specified in <i>resource</i> is not valid; or, for <b>setrlimit</b>() or <b>prlimit</b>(): <i>rlim-&gt;rlim_cur</i> was greater than <i>rlim-&gt;rlim_max</i>.</dd> 
<dt><b>EPERM</b></dt> 
<dd>An unprivileged process tried to raise the hard limit; the <b>CAP_SYS_RESOURCE</b> capability is required to do this.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The caller tried to increase the hard <b>RLIMIT_NOFILE</b> limit above the maximum defined by <i>/proc/sys/fs/nr_open</i> (see <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5))</dd> 
<dt><b>EPERM</b></dt> 
<dd>(<b>prlimit</b>()) The calling process did not have permission to set limits for the process specified by <i>pid</i>.</dd> 
<dt><b>ESRCH</b></dt> 
<dd>Could not find a process with the ID specified in <i>pid</i>.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>getrlimit (), setrlimit (), prlimit ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<dl> 
<dt><b>getrlimit</b>()</dt> 
 
<dt><b>setrlimit</b>()</dt> 
<dd>POSIX.1-2024.</dd> 
<dt><b>prlimit</b>()</dt> 
<dd>Linux.</dd>
</dl>
<p><b>RLIMIT_MEMLOCK</b> and <b>RLIMIT_NPROC</b> derive from BSD and are not specified in POSIX.1; they are present on the BSDs and Linux, but on few other implementations. <b>RLIMIT_RSS</b> derives from BSD and is not specified in POSIX.1; it is nevertheless present on most implementations. <b>RLIMIT_MSGQUEUE</b>, <b>RLIMIT_NICE</b>, <b>RLIMIT_RTPRIO</b>, <b>RLIMIT_RTTIME</b>, and <b>RLIMIT_SIGPENDING</b> are Linux-specific.</p> <h2>HISTORY</h2>
<dl> 
<dt><b>getrlimit</b>()</dt> 
 
<dt><b>setrlimit</b>()</dt> 
<dd>4.3BSD, SVr4, SUSv1, POSIX.1-2001 XSI, POSIX.1-2024.</dd> 
<dt><b>prlimit</b>()</dt> 
<dd>Linux 2.6.36, glibc 2.13.</dd>
</dl> <h2>NOTES</h2>
<p>A child process created via <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) inherits its parent's resource limits. Resource limits are preserved across <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2).</p>
<p>Resource limits are per-process attributes that are shared by all of the threads in a process.</p>
<p>Lowering the soft limit for a resource below the process's current consumption of that resource will succeed (but will prevent the process from further increasing its consumption of the resource).</p>
<p>One can set the resource limits of the shell using the built-in <i>ulimit</i> command (<i>limit</i> in <b><a href="/docs/linux/man/1-csh/">csh</a></b>(1)). The shell's resource limits are inherited by the processes that it creates to execute commands.</p>
<p>Since Linux 2.6.24, the resource limits of any process can be inspected via <i>/proc/</i>pid<i>/limits</i>; see <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5).</p>
<p>Ancient systems provided a <b>vlimit</b>() function with a similar purpose to <b>setrlimit</b>(). For backward compatibility, glibc also provides <b>vlimit</b>(). All new applications should be written using <b>setrlimit</b>().</p> <h3>C library/kernel ABI differences</h3>
<p>Since glibc 2.13, the glibc <b>getrlimit</b>() and <b>setrlimit</b>() wrapper functions no longer invoke the corresponding system calls, but instead employ <b>prlimit</b>(), for the reasons described in BUGS.</p>
<p>The name of the glibc wrapper function is <b>prlimit</b>(); the underlying system call is <b>prlimit64</b>().</p> <h2>BUGS</h2>
<p>In older Linux kernels, the <b>SIGXCPU</b> and <b>SIGKILL</b> signals delivered when a process encountered the soft and hard <b>RLIMIT_CPU</b> limits were delivered one (CPU) second later than they should have been. This was fixed in Linux 2.6.8.</p>
<p>In Linux 2.6.x kernels before Linux 2.6.17, a <b>RLIMIT_CPU</b> limit of 0 is wrongly treated as &quot;no limit&quot; (like <b>RLIM_INFINITY</b>). Since Linux 2.6.17, setting a limit of 0 does have an effect, but is actually treated as a limit of 1 second.</p>
<p>A kernel bug means that <b>RLIMIT_RTPRIO</b> does not work in Linux 2.6.12; the problem is fixed in Linux 2.6.13.</p>
<p>In Linux 2.6.12, there was an off-by-one mismatch between the priority ranges returned by <b><a href="/docs/linux/man/2-getpriority/">getpriority</a></b>(2) and <b>RLIMIT_NICE</b>. This had the effect that the actual ceiling for the nice value was calculated as <i>19 - rlim_cur</i>. This was fixed in Linux 2.6.13.</p>
<p>Since Linux 2.6.12, if a process reaches its soft <b>RLIMIT_CPU</b> limit and has a handler installed for <b>SIGXCPU</b>, then, in addition to invoking the signal handler, the kernel increases the soft limit by one second. This behavior repeats if the process continues to consume CPU time, until the hard limit is reached, at which point the process is killed. Other implementations do not change the <b>RLIMIT_CPU</b> soft limit in this manner, and the Linux behavior is probably not standards conformant; portable applications should avoid relying on this Linux-specific behavior. The Linux-specific <b>RLIMIT_RTTIME</b> limit exhibits the same behavior when the soft limit is encountered.</p>
<p>Kernels before Linux 2.4.22 did not diagnose the error <b>EINVAL</b> for <b>setrlimit</b>() when <i>rlim-&gt;rlim_cur</i> was greater than <i>rlim-&gt;rlim_max</i>.</p>
<p>Linux doesn't return an error when an attempt to set <b>RLIMIT_CPU</b> has failed, for compatibility reasons.</p> <h3>Representation of &quot;large&quot; resource limit values on 32-bit platforms</h3>
<p>The glibc <b>getrlimit</b>() and <b>setrlimit</b>() wrapper functions use a 64-bit <i>rlim_t</i> data type, even on 32-bit platforms. However, the <i>rlim_t</i> data type used in the <b>getrlimit</b>() and <b>setrlimit</b>() system calls is a (32-bit) <i>unsigned long</i>. Furthermore, in Linux, the kernel represents resource limits on 32-bit platforms as <i>unsigned long</i>. However, a 32-bit data type is not wide enough. The most pertinent limit here is <b>RLIMIT_FSIZE</b>, which specifies the maximum size to which a file can grow: to be useful, this limit must be represented using a type that is as wide as the type used to represent file offsets—that is, as wide as a 64-bit <b>off_t</b> (assuming a program compiled with <i>_FILE_OFFSET_BITS=64</i>).</p>
<p>To work around this kernel limitation, if a program tried to set a resource limit to a value larger than can be represented in a 32-bit <i>unsigned long</i>, then the glibc <b>setrlimit</b>() wrapper function silently converted the limit value to <b>RLIM_INFINITY</b>. In other words, the requested resource limit setting was silently ignored.</p>
<p>Since glibc 2.13, glibc works around the limitations of the <b>getrlimit</b>() and <b>setrlimit</b>() system calls by implementing <b>setrlimit</b>() and <b>getrlimit</b>() as wrapper functions that call <b>prlimit</b>().</p> <h2>EXAMPLES</h2>
<p>The program below demonstrates the use of <b>prlimit</b>().</p>

<pre>#define _GNU_SOURCE
#define _FILE_OFFSET_BITS 64
#include &lt;err.h&gt;
#include &lt;stdint.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;sys/resource.h&gt;
#include &lt;time.h&gt;
int
main(int argc, char *argv[])
{
    pid_t          pid;
    struct rlimit  old, new;
    struct rlimit  *newp;
    if (!(argc == 2 || argc == 4)) {
        fprintf(stderr, &quot;Usage: %s &lt;pid&gt; [&lt;new-soft-limit&gt; &quot;
                &quot;&lt;new-hard-limit&gt;]\n&quot;, argv[0]);
        exit(EXIT_FAILURE);
    }
    pid = atoi(argv[1]);        /* PID of target process */
    newp = NULL;
    if (argc == 4) {
        new.rlim_cur = atoi(argv[2]);
        new.rlim_max = atoi(argv[3]);
        newp = &amp;new;
    }
    /* Set CPU time limit of target process; retrieve and display
       previous limit */
    if (prlimit(pid, RLIMIT_CPU, newp, &amp;old) == -1)
        err(EXIT_FAILURE, &quot;prlimit-1&quot;);
    printf(&quot;Previous limits: soft=%jd; hard=%jd\n&quot;,
           (intmax_t) old.rlim_cur, (intmax_t) old.rlim_max);
    /* Retrieve and display new CPU time limit */
    if (prlimit(pid, RLIMIT_CPU, NULL, &amp;old) == -1)
        err(EXIT_FAILURE, &quot;prlimit-2&quot;);
    printf(&quot;New limits: soft=%jd; hard=%jd\n&quot;,
           (intmax_t) old.rlim_cur, (intmax_t) old.rlim_max);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-prlimit/">prlimit</a></b>(1), <b><a href="/docs/linux/man/2-dup/">dup</a></b>(2), <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2), <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2), <b><a href="/docs/linux/man/2-getrusage/">getrusage</a></b>(2), <b><a href="/docs/linux/man/2-mlock/">mlock</a></b>(2), <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2), <b><a href="/docs/linux/man/2-open/">open</a></b>(2), <b><a href="/docs/linux/man/2-quotactl/">quotactl</a></b>(2), <b><a href="/docs/linux/man/2-sbrk/">sbrk</a></b>(2), <b><a href="/docs/linux/man/2-shmctl/">shmctl</a></b>(2), <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3), <b><a href="/docs/linux/man/3-sigqueue/">sigqueue</a></b>(3), <b><a href="/docs/linux/man/3-ulimit/">ulimit</a></b>(3), <b><a href="/docs/linux/man/5-core/">core</a></b>(5), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7), <b><a href="/docs/linux/man/7-cgroups/">cgroups</a></b>(7), <b><a href="/docs/linux/man/7-credentials/">credentials</a></b>(7), <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7)</p>

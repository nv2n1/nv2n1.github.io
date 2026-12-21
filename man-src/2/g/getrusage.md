---

title: "getrusage(2)"
name: "getrusage"
section: "2"
letter: "g"
url: "/docs/linux/man/2-getrusage/"
description: "getrusage – get resource usage"
---

<p>getrusage – get resource usage</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/resource.h&gt;
int getrusage(int who, struct rusage *usage);</code></pre><h2>DESCRIPTION</h2>
<p><b>getrusage</b>() returns resource usage measures for <i>who</i>, which can be one of the following:</p>
<dl> 
<dt><b>RUSAGE_SELF</b></dt> 
<dd>Return resource usage statistics for the calling process, which is the sum of resources used by all threads in the process.</dd> 
<dt><b>RUSAGE_CHILDREN</b></dt> 
<dd>Return resource usage statistics for all children of the calling process that have terminated and been waited for. These statistics will include the resources used by grandchildren, and further removed descendants, if all of the intervening descendants waited on their terminated children.</dd> 
<dt><b>RUSAGE_THREAD</b> (since Linux 2.6.26)</dt> 
<dd>Return resource usage statistics for the calling thread. The <b>_GNU_SOURCE</b> feature test macro must be defined (before including <i>any</i> header file) in order to obtain the definition of this constant from <i>&lt;sys/resource.h&gt;</i>.</dd>
</dl>
<p>The resource usages are returned in the structure pointed to by <i>usage</i>, which has the following form:</p>

<pre>struct rusage {
    struct timeval ru_utime; /* user CPU time used */
    struct timeval ru_stime; /* system CPU time used */
    long   ru_maxrss;        /* maximum resident set size */
    long   ru_ixrss;         /* integral shared memory size */
    long   ru_idrss;         /* integral unshared data size */
    long   ru_isrss;         /* integral unshared stack size */
    long   ru_minflt;        /* page reclaims (soft page faults) */
    long   ru_majflt;        /* page faults (hard page faults) */
    long   ru_nswap;         /* swaps */
    long   ru_inblock;       /* block input operations */
    long   ru_oublock;       /* block output operations */
    long   ru_msgsnd;        /* IPC messages sent */
    long   ru_msgrcv;        /* IPC messages received */
    long   ru_nsignals;      /* signals received */
    long   ru_nvcsw;         /* voluntary context switches */
    long   ru_nivcsw;        /* involuntary context switches */
};
</pre><p>Not all fields are completed; unmaintained fields are set to zero by the kernel. (The unmaintained fields are provided for compatibility with other systems, and because they may one day be supported on Linux.) The fields are interpreted as follows:</p>
<dl> 
<dt><i>ru_utime</i></dt> 
<dd>This is the total amount of time spent executing in user mode, expressed in a <i>timeval</i> structure (seconds plus microseconds).</dd> 
<dt><i>ru_stime</i></dt> 
<dd>This is the total amount of time spent executing in kernel mode, expressed in a <i>timeval</i> structure (seconds plus microseconds).</dd> 
<dt><i>ru_maxrss</i> (since Linux 2.6.32)</dt> 
<dd>This is the maximum resident set size used (in KiB). For <b>RUSAGE_CHILDREN</b>, this is the resident set size of the largest child, not the maximum resident set size of the process tree.</dd> 
<dt><i>ru_ixrss</i> (unmaintained)</dt> 
<dd>This field is currently unused on Linux.</dd> 
<dt><i>ru_idrss</i> (unmaintained)</dt> 
<dd>This field is currently unused on Linux.</dd> 
<dt><i>ru_isrss</i> (unmaintained)</dt> 
<dd>This field is currently unused on Linux.</dd> 
<dt><i>ru_minflt</i></dt> 
<dd>The number of page faults serviced without any I/O activity; here, I/O activity is avoided by “reclaiming” a page frame from the list of pages awaiting reallocation.</dd> 
<dt><i>ru_majflt</i></dt> 
<dd>The number of page faults serviced that required I/O activity.</dd> 
<dt><i>ru_nswap</i> (unmaintained)</dt> 
<dd>This field is currently unused on Linux.</dd> 
<dt><i>ru_inblock</i> (since Linux 2.6.22)</dt> 
<dd>The number of times the filesystem had to perform input.</dd> 
<dt><i>ru_oublock</i> (since Linux 2.6.22)</dt> 
<dd>The number of times the filesystem had to perform output.</dd> 
<dt><i>ru_msgsnd</i> (unmaintained)</dt> 
<dd>This field is currently unused on Linux.</dd> 
<dt><i>ru_msgrcv</i> (unmaintained)</dt> 
<dd>This field is currently unused on Linux.</dd> 
<dt><i>ru_nsignals</i> (unmaintained)</dt> 
<dd>This field is currently unused on Linux.</dd> 
<dt><i>ru_nvcsw</i> (since Linux 2.6)</dt> 
<dd>The number of times a context switch resulted due to a process voluntarily giving up the processor before its time slice was completed (usually to await availability of a resource).</dd> 
<dt><i>ru_nivcsw</i> (since Linux 2.6)</dt> 
<dd>The number of times a context switch resulted due to a higher priority process becoming runnable or because the current process exceeded its time slice.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, zero is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd><i>usage</i> points outside the accessible address space.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>who</i> is invalid.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>getrusage ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p>
<p>POSIX.1 specifies <b>getrusage</b>(), but specifies only the fields <i>ru_utime</i> and <i>ru_stime</i>.</p>
<p><b>RUSAGE_THREAD</b> is Linux-specific.</p> <h2>HISTORY</h2>
<p>4.3BSD, SVr4, SUSv1, POSIX.1-2001 XSI.</p>
<p>Before Linux 2.6.9, if the disposition of <b>SIGCHLD</b> is set to <b>SIG_IGN</b> then the resource usages of child processes are automatically included in the value returned by <b>RUSAGE_CHILDREN</b>, although POSIX.1-2001 explicitly prohibits this. This nonconformance is rectified in Linux 2.6.9 and later.</p>
<p>The structure definition shown at the start of this page was taken from 4.3BSD Reno.</p>
<p>Ancient systems provided a <b>vtimes</b>() function with a similar purpose to <b>getrusage</b>(). For backward compatibility, glibc (up until Linux 2.32) also provides <b>vtimes</b>(). All new applications should be written using <b>getrusage</b>(). (Since Linux 2.33, glibc no longer provides an <b>vtimes</b>() implementation.)</p> <h2>NOTES</h2>
<p>Resource usage metrics are preserved across an <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-clock_gettime/">clock_gettime</a></b>(2), <b><a href="/docs/linux/man/2-getrlimit/">getrlimit</a></b>(2), <b><a href="/docs/linux/man/2-times/">times</a></b>(2), <b><a href="/docs/linux/man/2-wait/">wait</a></b>(2), <b><a href="/docs/linux/man/2-wait4/">wait4</a></b>(2), <b><a href="/docs/linux/man/3-clock/">clock</a></b>(3), <b>proc_pid_stat</b>(5), <b>proc_pid_io</b>(5)</p>

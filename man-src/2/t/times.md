---

title: "times(2)"
name: "times"
section: "2"
letter: "t"
url: "/docs/linux/man/2-times/"
description: "times – get process times"
---

<p>times – get process times</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/times.h&gt;
clock_t times(struct tms *buf);</code></pre><h2>DESCRIPTION</h2>
<p><b>times</b>() stores the current process times in the <i>struct tms</i> that <i>buf</i> points to. The <i>struct tms</i> is as defined in <i>&lt;sys/times.h&gt;</i>:</p>

<pre>struct tms {
    clock_t tms_utime;  /* user time */
    clock_t tms_stime;  /* system time */
    clock_t tms_cutime; /* user time of children */
    clock_t tms_cstime; /* system time of children */
};
</pre><p>The <i>tms_utime</i> field contains the CPU time spent executing instructions of the calling process. The <i>tms_stime</i> field contains the CPU time spent executing inside the kernel while performing tasks on behalf of the calling process.</p>
<p>The <i>tms_cutime</i> field contains the sum of the <i>tms_utime</i> and <i>tms_cutime</i> values for all waited-for terminated children. The <i>tms_cstime</i> field contains the sum of the <i>tms_stime</i> and <i>tms_cstime</i> values for all waited-for terminated children.</p>
<p>Times for terminated children (and their descendants) are added in at the moment <b><a href="/docs/linux/man/2-wait/">wait</a></b>(2) or <b><a href="/docs/linux/man/2-waitpid/">waitpid</a></b>(2) returns their process ID. In particular, times of grandchildren that the children did not wait for are never seen.</p>
<p>All times reported are in clock ticks.</p> <h2>RETURN VALUE</h2>
<p><b>times</b>() returns the number of clock ticks that have elapsed since an arbitrary point in the past. The return value may overflow the possible range of type <i>clock_t</i>. On error, <i>(clock_t) -1</i> is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd><i>tms</i> points outside the process's address space.</dd>
</dl> <h2>VERSIONS</h2>
<p>On Linux, the <i>buf</i> argument can be specified as NULL, with the result that <b>times</b>() just returns a function result. However, POSIX does not specify this behavior, and most other UNIX implementations require a non-NULL value for <i>buf</i>.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, SVr4, 4.3BSD.</p>
<p>In POSIX.1-1996 the symbol <b>CLK_TCK</b> (defined in <i>&lt;time.h&gt;</i>) is mentioned as obsolescent. It is obsolete now.</p>
<p>Before Linux 2.6.9, if the disposition of <b>SIGCHLD</b> is set to <b>SIG_IGN</b>, then the times of terminated children are automatically included in the <i>tms_cstime</i> and <i>tms_cutime</i> fields, although POSIX.1-2001 says that this should happen only if the calling process <b><a href="/docs/linux/man/2-wait/">wait</a></b>(2)s on its children. This nonconformance is rectified in Linux 2.6.9 and later.</p>
<p>On Linux, the “arbitrary point in the past” from which the return value of <b>times</b>() is measured has varied across kernel versions. On Linux 2.4 and earlier, this point is the moment the system was booted. Since Linux 2.6, this point is <i>(2^32/HZ) - 300</i> seconds before system boot time. This variability across kernel versions (and across UNIX implementations), combined with the fact that the returned value may overflow the range of <i>clock_t</i>, means that a portable application would be wise to avoid using this value. To measure changes in elapsed time, use <b><a href="/docs/linux/man/2-clock_gettime/">clock_gettime</a></b>(2) instead.</p>
<p>SVr1-3 returns <i>long</i> and the struct members are of type <i>time_t</i> although they store clock ticks, not seconds since the Epoch. V7 used <i>long</i> for the struct members, because it had no type <i>time_t</i> yet.</p> <h2>NOTES</h2>
<p>The number of clock ticks per second can be obtained using:</p>

<pre>sysconf(_SC_CLK_TCK);
</pre><p>Note that <b><a href="/docs/linux/man/3-clock/">clock</a></b>(3) also returns a value of type <i>clock_t</i>, but this value is measured in units of <b>CLOCKS_PER_SEC</b>, not the clock ticks used by <b>times</b>().</p> <h2>BUGS</h2>
<p>A limitation of the Linux system call conventions on some architectures (notably i386) means that on Linux 2.6 there is a small time window (41 seconds) soon after boot when <b>times</b>() can return -1, falsely indicating that an error occurred. The same problem can occur when the return value wraps past the maximum value that can be stored in <b>clock_t</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-time/">time</a></b>(1), <b><a href="/docs/linux/man/2-getrusage/">getrusage</a></b>(2), <b><a href="/docs/linux/man/2-wait/">wait</a></b>(2), <b><a href="/docs/linux/man/3-clock/">clock</a></b>(3), <b><a href="/docs/linux/man/3-sysconf/">sysconf</a></b>(3), <b><a href="/docs/linux/man/7-time/">time</a></b>(7)</p>

---

title: "clock_getcpuclockid(3)"
name: "clock_getcpuclockid"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clock_getcpuclockid/"
description: "clock_getcpuclockid – obtain ID of a process CPU-time clock"
---

<p>clock_getcpuclockid – obtain ID of a process CPU-time clock</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>), since glibc 2.17</p>
<p>Before glibc 2.17, Real-time library (<i>librt</i>, <i>-lrt</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;time.h&gt;
int clock_getcpuclockid(pid_t pid, clockid_t *clockid);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>clock_getcpuclockid():</p><pre><code>    _POSIX_C_SOURCE &gt;= 200112L</code></pre><h2>DESCRIPTION</h2>
<p>The <b>clock_getcpuclockid</b>() function obtains the ID of the CPU-time clock of the process whose ID is <i>pid</i>, and returns it in the location pointed to by <i>clockid</i>. If <i>pid</i> is zero, then the clock ID of the CPU-time clock of the calling process is returned.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>clock_getcpuclockid</b>() returns 0; on error, it returns one of the positive error numbers listed in ERRORS.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOSYS</b></dt> 
<dd>The kernel does not support obtaining the per-process CPU-time clock of another process, and <i>pid</i> does not specify the calling process.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The caller does not have permission to access the CPU-time clock of the process specified by <i>pid</i>. (Specified in POSIX.1-2001; does not occur on Linux unless the kernel does not support obtaining the per-process CPU-time clock of another process.)</dd> 
<dt><b>ESRCH</b></dt> 
<dd>There is no process with the ID <i>pid</i>.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>clock_getcpuclockid ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>glibc 2.2. POSIX.1-2001.</p> <h2>NOTES</h2>
<p>Calling <b><a href="/docs/linux/man/2-clock_gettime/">clock_gettime</a></b>(2) with the clock ID obtained by a call to <b>clock_getcpuclockid</b>() with a <i>pid</i> of 0, is the same as using the clock ID <b>CLOCK_PROCESS_CPUTIME_ID</b>.</p> <h2>EXAMPLES</h2>
<p>The example program below obtains the CPU-time clock ID of the process whose ID is given on the command line, and then uses <b><a href="/docs/linux/man/2-clock_gettime/">clock_gettime</a></b>(2) to obtain the time on that clock. An example run is the following:</p>

<pre>$<b> ./a.out 1</b>                 # Show CPU clock of init process
CPU-time clock for PID 1 is 2.213466748 seconds
</pre><h3>Program source</h3>

<pre>#define _XOPEN_SOURCE 600
#include &lt;stdint.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;time.h&gt;
#include &lt;unistd.h&gt;
int
main(int argc, char *argv[])
{
    clockid_t clockid;
    struct timespec ts;
    if (argc != 2) {
        fprintf(stderr, &quot;%s &lt;process-ID&gt;\n&quot;, argv[0]);
        exit(EXIT_FAILURE);
    }
    if (clock_getcpuclockid(atoi(argv[1]), &amp;clockid) != 0) {
        perror(&quot;clock_getcpuclockid&quot;);
        exit(EXIT_FAILURE);
    }
    if (clock_gettime(clockid, &amp;ts) == -1) {
        perror(&quot;clock_gettime&quot;);
        exit(EXIT_FAILURE);
    }
    printf(&quot;CPU-time clock for PID %s is %jd.%09ld seconds\n&quot;,
           argv[1], (intmax_t) ts.tv_sec, ts.tv_nsec);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-clock_getres/">clock_getres</a></b>(2), <b><a href="/docs/linux/man/2-timer_create/">timer_create</a></b>(2), <b><a href="/docs/linux/man/3-pthread_getcpuclockid/">pthread_getcpuclockid</a></b>(3), <b><a href="/docs/linux/man/7-time/">time</a></b>(7)</p>

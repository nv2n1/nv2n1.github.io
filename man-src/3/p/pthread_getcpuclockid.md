---
title: "pthread_getcpuclockid(3)"
name: "pthread_getcpuclockid"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pthread_getcpuclockid/"
description: "pthread_getcpuclockid – retrieve ID of a thread's CPU time clock"
---

<p>pthread_getcpuclockid – retrieve ID of a thread's CPU time clock</p> <h2>LIBRARY</h2>
<p>POSIX threads library (<i>libpthread</i>, <i>-lpthread</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pthread.h&gt;
#include &lt;time.h&gt;
int pthread_getcpuclockid(pthread_t thread, clockid_t *clockid);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pthread_getcpuclockid</b>() function obtains the ID of the CPU-time clock of the thread whose ID is given in <i>thread</i>, and returns it in the location pointed to by <i>clockid</i>.</p> <h2>RETURN VALUE</h2>
<p>On success, this function returns 0; on error, it returns a nonzero error number.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOENT</b></dt> 
<dd>Per-thread CPU time clocks are not supported by the system.</dd> 
<dt><b>ESRCH</b></dt> 
<dd>No thread with the ID <i>thread</i> could be found.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>pthread_getcpuclockid ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>glibc 2.2. POSIX.1-2001.</p> <h2>NOTES</h2>
<p>When <i>thread</i> refers to the calling thread, this function returns an identifier that refers to the same clock manipulated by <b><a href="/docs/linux/man/2-clock_gettime/">clock_gettime</a></b>(2) and <b><a href="/docs/linux/man/2-clock_settime/">clock_settime</a></b>(2) when given the clock ID <b>CLOCK_THREAD_CPUTIME_ID</b>.</p> <h2>EXAMPLES</h2>
<p>The program below creates a thread and then uses <b><a href="/docs/linux/man/2-clock_gettime/">clock_gettime</a></b>(2) to retrieve the total process CPU time, and the per-thread CPU time consumed by the two threads. The following shell session shows an example run:</p>

<pre>$<b> ./a.out</b>;
Main thread sleeping
Subthread starting infinite loop
Main thread consuming some CPU time...
Process total CPU time:    1.368
Main thread CPU time:      0.376
Subthread CPU time:        0.992
</pre><h3>Program source</h3>

<pre>/* Link with &quot;-lrt&quot; */
#include &lt;err.h&gt;
#include &lt;errno.h&gt;
#include &lt;pthread.h&gt;
#include &lt;stdint.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;string.h&gt;
#include &lt;sys/time.h&gt;
#include &lt;time.h&gt;
#include &lt;unistd.h&gt;
static void *
thread_start(void *arg)
{
    printf(&quot;Subthread starting infinite loop\n&quot;);
    for (;;)
        continue;
}
static void
pclock(char *msg, clockid_t cid)
{
    struct timespec ts;
    printf(&quot;%s&quot;, msg);
    if (clock_gettime(cid, &amp;ts) == -1)
        err(EXIT_FAILURE, &quot;clock_gettime&quot;);
    printf(&quot;%4jd.%03ld\n&quot;, (intmax_t) ts.tv_sec, ts.tv_nsec / 1000000);
}
int
main(void)
{
    pthread_t thread;
    clockid_t cid;
    int s;
    s = pthread_create(&amp;thread, NULL, thread_start, NULL);
    if (s != 0)
        errc(EXIT_FAILURE, s, &quot;pthread_create&quot;);
    printf(&quot;Main thread sleeping\n&quot;);
    sleep(1);
    printf(&quot;Main thread consuming some CPU time...\n&quot;);
    for (unsigned int j = 0; j &lt; 2000000; j++)
        getppid();
    pclock(&quot;Process total CPU time: &quot;, CLOCK_PROCESS_CPUTIME_ID);
    s = pthread_getcpuclockid(pthread_self(), &amp;cid);
    if (s != 0)
        errc(EXIT_FAILURE, s, &quot;pthread_getcpuclockid&quot;);
    pclock(&quot;Main thread CPU time:   &quot;, cid);
    /* The preceding 4 lines of code could have been replaced by:
       pclock(&quot;Main thread CPU time:   &quot;, CLOCK_THREAD_CPUTIME_ID); */
    s = pthread_getcpuclockid(thread, &amp;cid);
    if (s != 0)
        errc(EXIT_FAILURE, s, &quot;pthread_getcpuclockid&quot;);
    pclock(&quot;Subthread CPU time: 1    &quot;, cid);
    exit(EXIT_SUCCESS);         /* Terminates both threads */
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-clock_gettime/">clock_gettime</a></b>(2), <b><a href="/docs/linux/man/2-clock_settime/">clock_settime</a></b>(2), <b><a href="/docs/linux/man/2-timer_create/">timer_create</a></b>(2), <b><a href="/docs/linux/man/3-clock_getcpuclockid/">clock_getcpuclockid</a></b>(3), <b><a href="/docs/linux/man/3-pthread_self/">pthread_self</a></b>(3), <b><a href="/docs/linux/man/7-pthreads/">pthreads</a></b>(7), <b><a href="/docs/linux/man/7-time/">time</a></b>(7)</p>

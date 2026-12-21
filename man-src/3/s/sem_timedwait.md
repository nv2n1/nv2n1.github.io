---
title: "sem_timedwait(3)"
name: "sem_timedwait"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sem_timedwait/"
description: "sem_wait, sem_timedwait, sem_trywait – lock a semaphore"
---

<p>sem_wait, sem_timedwait, sem_trywait – lock a semaphore</p> <h2>LIBRARY</h2>
<p>POSIX threads library (<i>libpthread</i>, <i>-lpthread</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;semaphore.h&gt;
int sem_wait(sem_t *sem);
int sem_trywait(sem_t *sem);
int sem_timedwait(sem_t *restrict sem,
                  const struct timespec *restrict abs_timeout);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>sem_timedwait():</p><pre><code>    _POSIX_C_SOURCE &gt;= 200112L</code></pre><h2>DESCRIPTION</h2>
<p><b>sem_wait</b>() decrements (locks) the semaphore pointed to by <i>sem</i>. If the semaphore's value is greater than zero, then the decrement proceeds, and the function returns, immediately. If the semaphore currently has the value zero, then the call blocks until either it becomes possible to perform the decrement (i.e., the semaphore value rises above zero), or a signal handler interrupts the call.</p>
<p><b>sem_trywait</b>() is the same as <b>sem_wait</b>(), except that if the decrement cannot be immediately performed, then call returns an error (<i>errno</i> set to <b>EAGAIN</b>) instead of blocking.</p>
<p><b>sem_timedwait</b>() is the same as <b>sem_wait</b>(), except that <i>abs_timeout</i> specifies a limit on the amount of time that the call should block if the decrement cannot be immediately performed. The <i>abs_timeout</i> argument points to a <b><a href="/docs/linux/man/3-timespec/">timespec</a></b>(3) structure that specifies an absolute timeout in seconds and nanoseconds since the Epoch, 1970-01-01 00:00:00 +0000 (UTC).</p>
<p>If the timeout has already expired by the time of the call, and the semaphore could not be locked immediately, then <b>sem_timedwait</b>() fails with a timeout error (<i>errno</i> set to <b>ETIMEDOUT</b>).</p>
<p>If the operation can be performed immediately, then <b>sem_timedwait</b>() never fails with a timeout error, regardless of the value of <i>abs_timeout</i>. Furthermore, the validity of <i>abs_timeout</i> is not checked in this case.</p> <h2>RETURN VALUE</h2>
<p>All of these functions return 0 on success; on error, the value of the semaphore is left unchanged, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EAGAIN</b></dt> 
<dd>(<b>sem_trywait</b>()) The operation could not be performed without blocking (i.e., the semaphore currently has the value zero).</dd> 
<dt><b>EINTR</b></dt> 
<dd>The call was interrupted by a signal handler; see <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7).</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>sem</i> is not a valid semaphore.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>(<b>sem_timedwait</b>()) The value of <i>abs_timeout.tv_nsecs</i> is less than 0, or greater than or equal to 1000 million.</dd> 
<dt><b>ETIMEDOUT</b></dt> 
<dd>(<b>sem_timedwait</b>()) The call timed out before the semaphore could be locked.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>sem_wait (), sem_trywait (), sem_timedwait ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p> <h2>EXAMPLES</h2>
<p>The (somewhat trivial) program shown below operates on an unnamed semaphore. The program expects two command-line arguments. The first argument specifies a seconds value that is used to set an alarm timer to generate a <b>SIGALRM</b> signal. This handler performs a <b><a href="/docs/linux/man/3-sem_post/">sem_post</a></b>(3) to increment the semaphore that is being waited on in <i>main()</i> using <b>sem_timedwait</b>(). The second command-line argument specifies the length of the timeout, in seconds, for <b>sem_timedwait</b>(). The following shows what happens on two different runs of the program:</p>

<pre>$<b> ./a.out 2 3</b>
About to call sem_timedwait()
sem_post() from handler
sem_timedwait() succeeded
$<b> ./a.out 2 1</b>
About to call sem_timedwait()
sem_timedwait() timed out
</pre><h3>Program source</h3>

<pre>#include &lt;err.h&gt;
#include &lt;errno.h&gt;
#include &lt;semaphore.h&gt;
#include &lt;signal.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;time.h&gt;
#include &lt;unistd.h&gt;
#include &lt;assert.h&gt;
sem_t sem;
static void
handler(int sig)
{
    write(STDOUT_FILENO, &quot;sem_post() from handler\n&quot;, 24);
    if (sem_post(&amp;sem) == -1) {
        write(STDERR_FILENO, &quot;sem_post() failed\n&quot;, 18);
        _exit(EXIT_FAILURE);
    }
}
int
main(int argc, char *argv[])
{
    struct sigaction sa;
    struct timespec ts;
    int s;
    if (argc != 3) {
        fprintf(stderr, &quot;Usage: %s &lt;alarm-secs&gt; &lt;wait-secs&gt;\n&quot;,
                argv[0]);
        exit(EXIT_FAILURE);
    }
    if (sem_init(&amp;sem, 0, 0) == -1)
        err(EXIT_FAILURE, &quot;sem_init&quot;);
    /* Establish SIGALRM handler; set alarm timer using argv[1].  */
    sa.sa_handler = handler;
    sigemptyset(&amp;sa.sa_mask);
    sa.sa_flags = 0;
    if (sigaction(SIGALRM, &amp;sa, NULL) == -1)
        err(EXIT_FAILURE, &quot;sigaction&quot;);
    alarm(atoi(argv[1]));
    /* Calculate relative interval as current time plus
       number of seconds given argv[2].  */
    if (clock_gettime(CLOCK_REALTIME, &amp;ts) == -1)
        err(EXIT_FAILURE, &quot;clock_gettime&quot;);
    ts.tv_sec += atoi(argv[2]);
    printf(&quot;%s() about to call sem_timedwait()\n&quot;, __func__);
    while ((s = sem_timedwait(&amp;sem, &amp;ts)) == -1 &amp;&amp; errno == EINTR)
        continue;       /* Restart if interrupted by handler.  */
    /* Check what happened.  */
    if (s == -1) {
        if (errno == ETIMEDOUT)
            printf(&quot;sem_timedwait() timed out\n&quot;);
        else
            perror(&quot;sem_timedwait&quot;);
    } else
        printf(&quot;sem_timedwait() succeeded\n&quot;);
    exit((s == 0) ? EXIT_SUCCESS : EXIT_FAILURE);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-clock_gettime/">clock_gettime</a></b>(2), <b><a href="/docs/linux/man/3-sem_getvalue/">sem_getvalue</a></b>(3), <b><a href="/docs/linux/man/3-sem_post/">sem_post</a></b>(3), <b><a href="/docs/linux/man/3-timespec/">timespec</a></b>(3), <b><a href="/docs/linux/man/7-sem_overview/">sem_overview</a></b>(7), <b><a href="/docs/linux/man/7-time/">time</a></b>(7)</p>

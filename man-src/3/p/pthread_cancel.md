---
title: "pthread_cancel(3)"
name: "pthread_cancel"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pthread_cancel/"
description: "pthread_cancel – send a cancelation request to a thread"
---

<p>pthread_cancel – send a cancelation request to a thread</p> <h2>LIBRARY</h2>
<p>POSIX threads library (<i>libpthread</i>, <i>-lpthread</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pthread.h&gt;
int pthread_cancel(pthread_t thread);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pthread_cancel</b>() function sends a cancelation request to the thread <i>thread</i>. Whether and when the target thread reacts to the cancelation request depends on two attributes that are under the control of that thread: its cancelability <i>state</i> and <i>type</i>.</p>
<p>A thread's cancelability state, determined by <b><a href="/docs/linux/man/3-pthread_setcancelstate/">pthread_setcancelstate</a></b>(3), can be <i>enabled</i> (the default for new threads) or <i>disabled</i>. If a thread has disabled cancelation, then a cancelation request remains queued until the thread enables cancelation. If a thread has enabled cancelation, then its cancelability type determines when cancelation occurs.</p>
<p>A thread's cancelation type, determined by <b><a href="/docs/linux/man/3-pthread_setcanceltype/">pthread_setcanceltype</a></b>(3), may be either <i>asynchronous</i> or <i>deferred</i> (the default for new threads). Asynchronous cancelability means that the thread can be canceled at any time (usually immediately, but the system does not guarantee this). Deferred cancelability means that cancelation will be delayed until the thread next calls a function that is a <i>cancelation point</i>. A list of functions that are or may be cancelation points is provided in <b><a href="/docs/linux/man/7-pthreads/">pthreads</a></b>(7).</p>
<p>When a cancelation request is acted on, the following steps occur for <i>thread</i> (in this order):</p>
<dl> 
<dt>(1)</dt> 
<dd>Cancelation clean-up handlers are popped (in the reverse of the order in which they were pushed) and called. (See <b><a href="/docs/linux/man/3-pthread_cleanup_push/">pthread_cleanup_push</a></b>(3).)</dd> 
<dt>(2)</dt> 
<dd>Thread-specific data destructors are called, in an unspecified order. (See <b>pthread_key_create</b>(3).)</dd> 
<dt>(3)</dt> 
<dd>The thread is terminated. (See <b><a href="/docs/linux/man/3-pthread_exit/">pthread_exit</a></b>(3).)</dd>
</dl>
<p>The above steps happen asynchronously with respect to the <b>pthread_cancel</b>() call; the return status of <b>pthread_cancel</b>() merely informs the caller whether the cancelation request was successfully queued.</p>
<p>After a canceled thread has terminated, a join with that thread using <b><a href="/docs/linux/man/3-pthread_join/">pthread_join</a></b>(3) obtains <b>PTHREAD_CANCELED</b> as the thread's exit status. (Joining with a thread is the only way to know that cancelation has completed.)</p> <h2>RETURN VALUE</h2>
<p>On success, <b>pthread_cancel</b>() returns 0; on error, it returns a nonzero error number.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ESRCH</b></dt> 
<dd>No thread with the ID <i>thread</i> could be found.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>pthread_cancel ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>VERSIONS</h2>
<p>On Linux, cancelation is implemented using signals. Under the NPTL threading implementation, the first real-time signal (i.e., signal 32) is used for this purpose. On LinuxThreads, the second real-time signal is used, if real-time signals are available, otherwise <b>SIGUSR2</b> is used.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>glibc 2.0 POSIX.1-2001.</p> <h2>EXAMPLES</h2>
<p>The program below creates a thread and then cancels it. The main thread joins with the canceled thread to check that its exit status was <b>PTHREAD_CANCELED</b>. The following shell session shows what happens when we run the program:</p>

<pre>$ ./a.out
thread_func(): started; cancelation disabled
main(): sending cancelation request
thread_func(): about to enable cancelation
main(): thread was canceled
</pre><h3>Program source</h3>

<pre>#include &lt;err.h&gt;
#include &lt;pthread.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;unistd.h&gt;
static void *
thread_func(void *ignored_argument)
{
    int s;
    /* Disable cancelation for a while, so that we don't
       immediately react to a cancelation request.  */
    s = pthread_setcancelstate(PTHREAD_CANCEL_DISABLE, NULL);
    if (s != 0)
        errc(EXIT_FAILURE, s, &quot;pthread_setcancelstate&quot;);
    printf(&quot;%s(): started; cancelation disabled\n&quot;, __func__);
    sleep(5);
    printf(&quot;%s(): about to enable cancelation\n&quot;, __func__);
    s = pthread_setcancelstate(PTHREAD_CANCEL_ENABLE, NULL);
    if (s != 0)
        errc(EXIT_FAILURE, s, &quot;pthread_setcancelstate&quot;);
    /* sleep() is a cancelation point.  */
    sleep(1000);        /* Should get canceled while we sleep */
    /* Should never get here.  */
    printf(&quot;%s(): not canceled!\n&quot;, __func__);
    return NULL;
}
int
main(void)
{
    pthread_t thr;
    void *res;
    int s;
    /* Start a thread and then send it a cancelation request.  */
    s = pthread_create(&amp;thr, NULL, &amp;thread_func, NULL);
    if (s != 0)
        errc(EXIT_FAILURE, s, &quot;pthread_create&quot;);
    sleep(2);           /* Give thread a chance to get started */
    printf(&quot;%s(): sending cancelation request\n&quot;, __func__);
    s = pthread_cancel(thr);
    if (s != 0)
        errc(EXIT_FAILURE, s, &quot;pthread_cancel&quot;);
    /* Join with thread to see what its exit status was.  */
    s = pthread_join(thr, &amp;res);
    if (s != 0)
        errc(EXIT_FAILURE, s, &quot;pthread_join&quot;);
    if (res == PTHREAD_CANCELED)
        printf(&quot;%s(): thread was canceled\n&quot;, __func__);
    else
        printf(&quot;%s(): thread wasn't canceled (shouldn't happen!)\n&quot;,
               __func__);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pthread_cleanup_push/">pthread_cleanup_push</a></b>(3), <b><a href="/docs/linux/man/3-pthread_create/">pthread_create</a></b>(3), <b><a href="/docs/linux/man/3-pthread_exit/">pthread_exit</a></b>(3), <b><a href="/docs/linux/man/3-pthread_join/">pthread_join</a></b>(3), <b>pthread_key_create</b>(3), <b><a href="/docs/linux/man/3-pthread_setcancelstate/">pthread_setcancelstate</a></b>(3), <b><a href="/docs/linux/man/3-pthread_setcanceltype/">pthread_setcanceltype</a></b>(3), <b><a href="/docs/linux/man/3-pthread_testcancel/">pthread_testcancel</a></b>(3), <b><a href="/docs/linux/man/7-pthreads/">pthreads</a></b>(7)</p>

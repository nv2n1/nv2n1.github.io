---
title: "pthread_cond_timedwait(3)"
name: "pthread_cond_timedwait"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pthread_cond_timedwait/"
description: "pthread_cond_init, pthread_cond_signal, pthread_cond_broadcast, pthread_cond_wait, pthread_cond_timedwait, pthread_cond_destroy – operations on conditions"
---

<p>pthread_cond_init, pthread_cond_signal, pthread_cond_broadcast, pthread_cond_wait, pthread_cond_timedwait, pthread_cond_destroy – operations on conditions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pthread.h&gt;
pthread_cond_t cond = PTHREAD_COND_INITIALIZER;
int pthread_cond_init(pthread_cond_t *cond,
                      pthread_condattr_t *cond_attr);
int pthread_cond_signal(pthread_cond_t *cond);
int pthread_cond_broadcast(pthread_cond_t *cond);
int pthread_cond_wait(pthread_cond_t *cond, pthread_mutex_t *mutex);
int pthread_cond_timedwait(pthread_cond_t *cond, pthread_mutex_t *mutex,
                      const struct timespec *abstime);
int pthread_cond_destroy(pthread_cond_t *cond);</code></pre><h2>DESCRIPTION</h2>
<p>A condition (short for &quot;condition variable&quot;) is a synchronization device that allows threads to suspend execution and relinquish the processors until some predicate on shared data is satisfied. The basic operations on conditions are: signal the condition (when the predicate becomes true), and wait for the condition, suspending the thread execution until another thread signals the condition.</p>
<p>A condition variable must always be associated with a mutex, to avoid the race condition where a thread prepares to wait on a condition variable and another thread signals the condition just before the first thread actually waits on it.</p>
<p><b>pthread_cond_init</b>() initializes the condition variable <i>cond</i>, using the condition attributes specified in <i>cond_attr</i>, or default attributes if <i>cond_attr</i> is NULL. The LinuxThreads implementation supports no attributes for conditions, hence the <i>cond_attr</i> parameter is actually ignored.</p>
<p>Variables of type <i>pthread_cond_t</i> can also be initialized statically, using the constant <b>PTHREAD_COND_INITIALIZER</b>.</p>
<p><b>pthread_cond_signal</b>() restarts one of the threads that are waiting on the condition variable <i>cond</i>. If no threads are waiting on <i>cond</i>, nothing happens. If several threads are waiting on <i>cond</i>, exactly one is restarted, but it is not specified which.</p>
<p><b>pthread_cond_broadcast</b>() restarts all the threads that are waiting on the condition variable <i>cond</i>. Nothing happens if no threads are waiting on <i>cond</i>.</p>
<p><b>pthread_cond_wait</b>() atomically unlocks the <i>mutex</i> (as per <b>pthread_mutex_unlock</b>()) and waits for the condition variable <i>cond</i> to be signaled. The thread execution is suspended and does not consume any CPU time until the condition variable is signaled. The <i>mutex</i> must be locked by the calling thread on entrance to <b>pthread_cond_wait</b>(). Before returning to the calling thread, <b>pthread_cond_wait</b>() re-acquires <i>mutex</i> (as per <b>pthread_mutex_lock</b>()).</p>
<p>Unlocking the mutex and suspending on the condition variable is done atomically. Thus, if all threads always acquire the mutex before signaling the condition, this guarantees that the condition cannot be signaled (and thus ignored) between the time a thread locks the mutex and the time it waits on the condition variable. See CAVEATS below.</p>
<p><b>pthread_cond_timedwait</b>() atomically unlocks <i>mutex</i> and waits on <i>cond</i>, as <b>pthread_cond_wait</b>() does, but it also bounds the duration of the wait. If <i>cond</i> has not been signaled within the amount of time specified by <i>abstime</i>, the mutex <i>mutex</i> is re-acquired and <b>pthread_cond_timedwait</b>() returns the error <b>ETIMEDOUT</b>. The <i>abstime</i> parameter specifies an absolute time, with the same origin as <b><a href="/docs/linux/man/2-time/">time</a></b>(2) and <b><a href="/docs/linux/man/2-gettimeofday/">gettimeofday</a></b>(2): an <i>abstime</i> of 0 corresponds to 00:00:00 GMT, January 1, 1970.</p>
<p><b>pthread_cond_destroy</b>() destroys a condition variable, freeing the resources it might hold. No threads must be waiting on the condition variable on entrance to <b>pthread_cond_destroy</b>(). In the LinuxThreads implementation, no resources are associated with condition variables, thus <b>pthread_cond_destroy</b>() actually does nothing except checking that the condition has no waiting threads.</p> <h2>CANCELLATION</h2>
<p><b>pthread_cond_wait</b>() and <b>pthread_cond_timedwait</b>() are cancelation points. If a thread is cancelled while suspended in one of these functions, the thread immediately resumes execution, then locks again the <i>mutex</i> argument to <b>pthread_cond_wait</b>() and <b>pthread_cond_timedwait</b>(), and finally executes the cancelation. Consequently, cleanup handlers are assured that <i>mutex</i> is locked when they are called.</p> <h2>ASYNC-SIGNAL SAFETY</h2>
<p>The condition functions are not async-signal safe, and should not be called from a signal handler. In particular, calling <b>pthread_cond_signal</b>() or <b>pthread_cond_broadcast</b>() from a signal handler may deadlock the calling thread.</p> <h2>RETURN VALUE</h2>
<p>All condition variable functions return 0 on success and a non-zero error code on error.</p> <h2>ERRORS</h2>
<p><b>pthread_cond_init</b>(), <b>pthread_cond_signal</b>(), <b>pthread_cond_broadcast</b>(), and <b>pthread_cond_wait</b>() never return an error code.</p>
<p>The <b>pthread_cond_timedwait</b>() function returns the following error codes on error:</p> <dl> 
<dt><b>ETIMEDOUT</b></dt> 
<dd>The condition variable was not signaled until the timeout specified by <i>abstime .</i></dd>
</dl> <p>The <b>pthread_cond_destroy</b>() function returns the following error code on error:</p> <dl> 
<dt><b>EBUSY</b></dt> 
<dd>Some threads are currently waiting on <i>cond .</i></dd>
</dl> <h2>SEE ALSO</h2>
<p><b>pthread_condattr_init</b>(3), <b>pthread_mutex_lock</b>(3), <b>pthread_mutex_unlock</b>(3), <b><a href="/docs/linux/man/2-gettimeofday/">gettimeofday</a></b>(2), <b><a href="/docs/linux/man/2-nanosleep/">nanosleep</a></b>(2).</p> <h2>CAVEATS</h2>
<p>The implementation of the provided functions until glibc 2.25 used an internal data lock. This lock did not support priority-inheritance and was subject to unbounded priority inversion, visible on a real-time system.</p>
<p>After the rewrite of the implementation in glibc 2.25 the usage of internal lock changed. The internal lock is always acquired by the signaling functions <b>pthread_cond_signal</b>() and <b>pthread_cond_broadcast</b>(). The waiting function acquires the lock if the waiting process was interrupted. The interruption can be caused for instance by a specified timeout, and denoted by the error value <b>ETIMEDOUTA</b>, or by a received signal, which is denoted by the error value <b>EINTR</b>.</p> <h2>EXAMPLE</h2>
<p>Consider two shared variables <i>x</i> and <i>y ,</i> protected by the mutex <i>mut</i>, and a condition variable <i>cond</i> that is to be signaled whenever <i>x</i> becomes greater than <i>y</i>.</p>
 <pre>int x,y;
pthread_mutex_t mut = PTHREAD_MUTEX_INITIALIZER;
pthread_cond_t cond = PTHREAD_COND_INITIALIZER;
</pre> <pre></pre>
<p>Waiting until <i>x</i> is greater than <i>y</i> is performed as follows:</p>
 <pre>pthread_mutex_lock(&amp;mut);
while (x &lt;= y) {
        pthread_cond_wait(&amp;cond, &amp;mut);
}
/* operate on x and y */
pthread_mutex_unlock(&amp;mut);
</pre> <pre></pre>
<p>Modifications on <i>x</i> and <i>y</i> that may cause <i>x</i> to become greater than <i>y</i> should signal the condition if needed:</p>
 <pre>pthread_mutex_lock(&amp;mut);
/* modify x and y */
if (x &gt; y) pthread_cond_broadcast(&amp;cond);
pthread_mutex_unlock(&amp;mut);
</pre> <pre></pre>
<p>If it can be proved that at most one waiting thread needs to be waken up (for instance, if there are only two threads communicating through <i>x</i> and <i>y</i>), <b>pthread_cond_signal</b>() can be used as a slightly more efficient alternative to <b>pthread_cond_broadcast</b>(). In doubt, use <b>pthread_cond_broadcast</b>().</p>
<p>To wait for <i>x</i> to become greater than <i>y</i> with a timeout of 5 seconds, do:</p>
 <pre>struct timeval now;
struct timespec timeout;
int retcode;
pthread_mutex_lock(&amp;mut);
gettimeofday(&amp;now);
timeout.tv_sec = now.tv_sec + 5;
timeout.tv_nsec = now.tv_usec * 1000;
retcode = 0;
while (x &lt;= y &amp;&amp; retcode != ETIMEDOUT) {
        retcode = pthread_cond_timedwait(&amp;cond, &amp;mut, &amp;timeout);
}
if (retcode == ETIMEDOUT) {
        /* timeout occurred */
} else {
        /* operate on x and y */
}
pthread_mutex_unlock(&amp;mut);
</pre> <pre></pre>

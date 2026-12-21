---
title: "pthread_mutexattr_getrobust_np(3)"
name: "pthread_mutexattr_getrobust_np"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pthread_mutexattr_getrobust_np/"
description: "pthread_mutexattr_getrobust, pthread_mutexattr_setrobust – get and set the robustness attribute of a mutex attributes object"
---

<p>pthread_mutexattr_getrobust, pthread_mutexattr_setrobust – get and set the robustness attribute of a mutex attributes object</p> <h2>LIBRARY</h2>
<p>POSIX threads library (<i>libpthread</i>, <i>-lpthread</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pthread.h&gt;
int pthread_mutexattr_getrobust(const pthread_mutexattr_t *attr,
                                int *robustness);
int pthread_mutexattr_setrobust(pthread_mutexattr_t *attr,
                                int robustness);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>pthread_mutexattr_getrobust(), pthread_mutexattr_setrobust():</p><pre><code>    _POSIX_C_SOURCE &gt;= 200809L</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pthread_mutexattr_getrobust</b>() function places the value of the robustness attribute of the mutex attributes object referred to by <i>attr</i> in <i>*robustness</i>. The <b>pthread_mutexattr_setrobust</b>() function sets the value of the robustness attribute of the mutex attributes object referred to by <i>attr</i> to the value specified in <i>*robustness</i>.</p>
<p>The robustness attribute specifies the behavior of the mutex when the owning thread dies without unlocking the mutex. The following values are valid for <i>robustness</i>:</p>
<dl> 
<dt><b>PTHREAD_MUTEX_STALLED</b></dt> 
<dd>This is the default value for a mutex attributes object. If a mutex is initialized with the <b>PTHREAD_MUTEX_STALLED</b> attribute and its owner dies without unlocking it, the mutex remains locked afterwards and any future attempts to call <b>pthread_mutex_lock</b>(3) on the mutex will block indefinitely.</dd> 
<dt><b>PTHREAD_MUTEX_ROBUST</b></dt> 
<dd>If a mutex is initialized with the <b>PTHREAD_MUTEX_ROBUST</b> attribute and its owner dies without unlocking it, any future attempts to call <b>pthread_mutex_lock</b>(3) on this mutex will succeed and return <b>EOWNERDEAD</b> to indicate that the original owner no longer exists and the mutex is in an inconsistent state. Usually after <b>EOWNERDEAD</b> is returned, the next owner should call <b><a href="/docs/linux/man/3-pthread_mutex_consistent/">pthread_mutex_consistent</a></b>(3) on the acquired mutex to make it consistent again before using it any further.</dd>
<dd>If the next owner unlocks the mutex using <b>pthread_mutex_unlock</b>(3) before making it consistent, the mutex will be permanently unusable and any subsequent attempts to lock it using <b>pthread_mutex_lock</b>(3) will fail with the error <b>ENOTRECOVERABLE</b>. The only permitted operation on such a mutex is <b>pthread_mutex_destroy</b>(3).</dd> 
 
<dd>If the next owner terminates before calling <b><a href="/docs/linux/man/3-pthread_mutex_consistent/">pthread_mutex_consistent</a></b>(3), further <b>pthread_mutex_lock</b>(3) operations on this mutex will still return <b>EOWNERDEAD</b>.</dd></dl>
<p>Note that the <i>attr</i> argument of <b>pthread_mutexattr_getrobust</b>() and <b>pthread_mutexattr_setrobust</b>() should refer to a mutex attributes object that was initialized by <b>pthread_mutexattr_init</b>(3), otherwise the behavior is undefined.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return 0. On error, they return a positive error number.</p>
<p>In the glibc implementation, <b>pthread_mutexattr_getrobust</b>() always return zero.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>A value other than <b>PTHREAD_MUTEX_STALLED</b> or <b>PTHREAD_MUTEX_ROBUST</b> was passed to <b>pthread_mutexattr_setrobust</b>().</dd>
</dl> <h2>VERSIONS</h2>
<p>In the Linux implementation, when using process-shared robust mutexes, a waiting thread also receives the <b>EOWNERDEAD</b> notification if the owner of a robust mutex performs an <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2) without first unlocking the mutex. POSIX.1 does not specify this detail, but the same behavior also occurs in at least some other implementations.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>glibc 2.12. POSIX.1-2008.</p>
<p>Before the addition of <b>pthread_mutexattr_getrobust</b>() and <b>pthread_mutexattr_setrobust</b>() to POSIX, glibc defined the following equivalent nonstandard functions if <b>_GNU_SOURCE</b> was defined:</p>

<pre><b>[[deprecated]]</b>
<b>int pthread_mutexattr_getrobust_np(const pthread_mutexattr_t *</b><i>attr</i><b>,</b>
<b>                                   int *</b><i>robustness</i><b>);</b>
<b>[[deprecated]]</b>
<b>int pthread_mutexattr_setrobust_np(const pthread_mutexattr_t *</b><i>attr</i><b>,</b>
<b>                                   int </b><i>robustness</i><b>);</b></pre>
<p>Correspondingly, the constants <b>PTHREAD_MUTEX_STALLED_NP</b> and <b>PTHREAD_MUTEX_ROBUST_NP</b> were also defined.</p>
<p>These GNU-specific APIs, which first appeared in glibc 2.4, are nowadays obsolete and should not be used in new programs; since glibc 2.34 these APIs are marked as deprecated.</p> <h2>EXAMPLES</h2>
<p>The program below demonstrates the use of the robustness attribute of a mutex attributes object. In this program, a thread holding the mutex dies prematurely without unlocking the mutex. The main thread subsequently acquires the mutex successfully and gets the error <b>EOWNERDEAD</b>, after which it makes the mutex consistent.</p>
<p>The following shell session shows what we see when running this program:</p>

<pre>$<b> ./a.out</b>;
[original owner] Setting lock...
[original owner] Locked.  Now exiting without unlocking.
[main] Attempting to lock the robust mutex.
[main] pthread_mutex_lock() returned EOWNERDEAD
[main] Now make the mutex consistent
[main] Mutex is now consistent; unlocking
</pre><h3>Program source</h3>
<pre>#include &lt;err.h&gt;
#include &lt;errno.h&gt;
#include &lt;pthread.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;unistd.h&gt;
static pthread_mutex_t mtx;
static void *
original_owner_thread(void *ptr)
{
    printf(&quot;[original owner] Setting lock...\n&quot;);
    pthread_mutex_lock(&amp;mtx);
    printf(&quot;[original owner] Locked.  Now exiting without unlocking.\n&quot;);
    pthread_exit(NULL);
}
int
main(void)
{
    pthread_t thr;
    pthread_mutexattr_t attr;
    int s;
    pthread_mutexattr_init(&amp;attr);
    pthread_mutexattr_setrobust(&amp;attr, PTHREAD_MUTEX_ROBUST);
    pthread_mutex_init(&amp;mtx, &amp;attr);
    pthread_create(&amp;thr, NULL, original_owner_thread, NULL);
    sleep(2);
    /* &quot;original_owner_thread&quot; should have exited by now.  */
    printf(&quot;[main] Attempting to lock the robust mutex.\n&quot;);
    s = pthread_mutex_lock(&amp;mtx);
    if (s == EOWNERDEAD) {
        printf(&quot;[main] pthread_mutex_lock() returned EOWNERDEAD\n&quot;);
        printf(&quot;[main] Now make the mutex consistent\n&quot;);
        s = pthread_mutex_consistent(&amp;mtx);
        if (s != 0)
            errc(EXIT_FAILURE, s, &quot;pthread_mutex_consistent&quot;);
        printf(&quot;[main] Mutex is now consistent; unlocking\n&quot;);
        s = pthread_mutex_unlock(&amp;mtx);
        if (s != 0)
            errc(EXIT_FAILURE, s, &quot;pthread_mutex_unlock&quot;);
        exit(EXIT_SUCCESS);
    } else if (s == 0) {
        printf(&quot;[main] pthread_mutex_lock() unexpectedly succeeded\n&quot;);
        exit(EXIT_FAILURE);
    } else {
        printf(&quot;[main] pthread_mutex_lock() unexpectedly failed\n&quot;);
        errc(EXIT_FAILURE, s, &quot;pthread_mutex_lock&quot;);
    }
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-get_robust_list/">get_robust_list</a></b>(2), <b><a href="/docs/linux/man/2-set_robust_list/">set_robust_list</a></b>(2), <b><a href="/docs/linux/man/3-pthread_mutex_consistent/">pthread_mutex_consistent</a></b>(3), <b>pthread_mutex_init</b>(3), <b>pthread_mutex_lock</b>(3), <b><a href="/docs/linux/man/7-pthreads/">pthreads</a></b>(7)</p>

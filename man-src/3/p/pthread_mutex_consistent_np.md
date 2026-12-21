---
title: "pthread_mutex_consistent_np(3)"
name: "pthread_mutex_consistent_np"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pthread_mutex_consistent_np/"
description: "pthread_mutex_consistent – make a robust mutex consistent"
---

<p>pthread_mutex_consistent – make a robust mutex consistent</p> <h2>LIBRARY</h2>
<p>POSIX threads library (<i>libpthread</i>, <i>-lpthread</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pthread.h&gt;
int pthread_mutex_consistent(pthread_mutex_t *mutex);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>pthread_mutex_consistent():</p><pre><code>    _POSIX_C_SOURCE &gt;= 200809L</code></pre><h2>DESCRIPTION</h2>
<p>This function makes a robust mutex consistent if it is in an inconsistent state. A mutex can be left in an inconsistent state if its owner terminates while holding the mutex, in which case the next owner who acquires the mutex will succeed and be notified by a return value of <b>EOWNERDEAD</b> from a call to <b>pthread_mutex_lock</b>().</p> <h2>RETURN VALUE</h2>
<p>On success, <i>pthread_mutex_consistent</i>() returns 0. Otherwise, it returns a positive error number to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The mutex is either not robust or is not in an inconsistent state.</dd>
</dl> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>glibc 2.12. POSIX.1-2008.</p>
<p>Before the addition of <b>pthread_mutex_consistent</b>() to POSIX, glibc defined the following equivalent nonstandard function if <b>_GNU_SOURCE</b> was defined:</p>

<pre><b>[[deprecated]]</b>
<b>int pthread_mutex_consistent_np(const pthread_mutex_t *</b><i>mutex</i><b>);</b></pre>
<p>This GNU-specific API, which first appeared in glibc 2.4, is nowadays obsolete and should not be used in new programs; since glibc 2.34 it has been marked as deprecated.</p> <h2>NOTES</h2>
<p><b>pthread_mutex_consistent</b>() simply informs the implementation that the state (shared data) guarded by the mutex has been restored to a consistent state and that normal operations can now be performed with the mutex. It is the application's responsibility to ensure that the shared data has been restored to a consistent state before calling <b>pthread_mutex_consistent</b>().</p> <h2>EXAMPLES</h2>
<p>See <b><a href="/docs/linux/man/3-pthread_mutexattr_setrobust/">pthread_mutexattr_setrobust</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b>pthread_mutex_lock</b>(3), <b><a href="/docs/linux/man/3-pthread_mutexattr_getrobust/">pthread_mutexattr_getrobust</a></b>(3), <b>pthread_mutexattr_init</b>(3), <b><a href="/docs/linux/man/3-pthread_mutexattr_setrobust/">pthread_mutexattr_setrobust</a></b>(3), <b><a href="/docs/linux/man/7-pthreads/">pthreads</a></b>(7)</p>

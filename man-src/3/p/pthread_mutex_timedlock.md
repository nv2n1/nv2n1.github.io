---
title: "pthread_mutex_timedlock(3)"
name: "pthread_mutex_timedlock"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pthread_mutex_timedlock/"
description: "pthread_mutex_timedlock – lock a mutex"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>pthread_mutex_timedlock – lock a mutex</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pthread.h&gt;
#include &lt;time.h&gt;
int pthread_mutex_timedlock(pthread_mutex_t *restrict mutex,
    const struct timespec *restrict abstime);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>pthread_mutex_timedlock</i>() function shall lock the mutex object referenced by <i>mutex</i>. If the mutex is already locked, the calling thread shall block until the mutex becomes available as in the <i>pthread_mutex_lock</i>() function. If the mutex cannot be locked without waiting for another thread to unlock the mutex, this wait shall be terminated when the specified timeout expires.</p>
<p>The timeout shall expire when the absolute time specified by <i>abstime</i> passes, as measured by the clock on which timeouts are based (that is, when the value of that clock equals or exceeds <i>abstime</i>), or if the absolute time specified by <i>abstime</i> has already been passed at the time of the call.</p>
<p>The timeout shall be based on the CLOCK_REALTIME clock. The resolution of the timeout shall be the resolution of the clock on which it is based. The <b>timespec</b> data type is defined in the <i>&lt;time.h&gt;</i> header.</p>
<p>Under no circumstance shall the function fail with a timeout if the mutex can be locked immediately. The validity of the <i>abstime</i> parameter need not be checked if the mutex can be locked immediately.</p>
<p>As a consequence of the priority inheritance rules (for mutexes initialized with the PRIO_INHERIT protocol), if a timed mutex wait is terminated because its timeout expires, the priority of the owner of the mutex shall be adjusted as necessary to reflect the fact that this thread is no longer among the threads waiting for the mutex.</p>
<p>If <i>mutex</i> is a robust mutex and the process containing the owning thread terminated while holding the mutex lock, a call to <i>pthread_mutex_timedlock</i>() shall return the error value <b>[EOWNERDEAD]</b>. If <i>mutex</i> is a robust mutex and the owning thread terminated while holding the mutex lock, a call to <i>pthread_mutex_timedlock</i>() may return the error value <b>[EOWNERDEAD]</b> even if the process in which the owning thread resides has not terminated. In these cases, the mutex is locked by the thread but the state it protects is marked as inconsistent. The application should ensure that the state is made consistent for reuse and when that is complete call <i>pthread_mutex_consistent</i>(). If the application is unable to recover the state, it should unlock the mutex without a prior call to <i>pthread_mutex_consistent</i>(), after which the mutex is marked permanently unusable.</p>
<p>If <i>mutex</i> does not refer to an initialized mutex object, the behavior is undefined.</p> <h2>RETURN VALUE</h2>
<p>If successful, the <i>pthread_mutex_timedlock</i>() function shall return zero; otherwise, an error number shall be returned to indicate the error.</p> <h2>ERRORS</h2>
<p>The <i>pthread_mutex_timedlock</i>() function shall fail if:</p>
<dl> 
<dt><b>EAGAIN</b></dt> 
<dd>The mutex could not be acquired because the maximum number of recursive locks for <i>mutex</i> has been exceeded.</dd> 
<dt><b>EDEADLK</b></dt> 
<dd>The mutex type is PTHREAD_MUTEX_ERRORCHECK and the current thread already owns the mutex.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The mutex was created with the protocol attribute having the value PTHREAD_PRIO_PROTECT and the calling thread's priority is higher than the mutex' current priority ceiling.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The process or thread would have blocked, and the <i>abstime</i> parameter specified a nanoseconds field value less than zero or greater than or equal to 1000 million.</dd> 
<dt><b>ENOTRECOVERABLE</b></dt> 
<dd>The state protected by the mutex is not recoverable.</dd> 
<dt><b>EOWNERDEAD</b></dt> 
<dd>The mutex is a robust mutex and the process containing the previous owning thread terminated while holding the mutex lock. The mutex lock shall be acquired by the calling thread and it is up to the new owner to make the state consistent.</dd> 
<dt><b>ETIMEDOUT</b></dt> 
<dd>The mutex could not be locked before the specified timeout expired.</dd>
</dl>
<p>The <i>pthread_mutex_timedlock</i>() function may fail if:</p>
<dl> 
<dt><b>EDEADLK</b></dt> 
<dd>A deadlock condition was detected.</dd> 
<dt><b>EOWNERDEAD</b></dt> 
<dd>The mutex is a robust mutex and the previous owning thread terminated while holding the mutex lock. The mutex lock shall be acquired by the calling thread and it is up to the new owner to make the state consistent.</dd>
</dl>
<p>This function shall not return an error code of <b>[EINTR]</b>.</p>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>Applications that have assumed that non-zero return values are errors will need updating for use with robust mutexes, since a valid return for a thread acquiring a mutex which is protecting a currently inconsistent state is <b>[EOWNERDEAD]</b>. Applications that do not check the error returns, due to ruling out the possibility of such errors arising, should not use robust mutexes. If an application is supposed to work with normal and robust mutexes, it should check all return values for error conditions and if necessary take appropriate action.</p> <h2>RATIONALE</h2>
<p>Refer to <i><i>pthread_mutex_lock</i>()</i>.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>pthread_mutex_destroy</i>()</i>, <i><i>pthread_mutex_lock</i>()</i>, <i><i>time</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i>Section 4.12</i>, <i>Memory Synchronization</i>, <i><b>&lt;pthread.h&gt;</b></i>, <i><b>&lt;time.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>

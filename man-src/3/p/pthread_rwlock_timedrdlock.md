---
title: "pthread_rwlock_timedrdlock(3)"
name: "pthread_rwlock_timedrdlock"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pthread_rwlock_timedrdlock/"
description: "pthread_rwlock_timedrdlock – lock a read-write lock for reading"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>pthread_rwlock_timedrdlock – lock a read-write lock for reading</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pthread.h&gt;
#include &lt;time.h&gt;
int pthread_rwlock_timedrdlock(pthread_rwlock_t *restrict rwlock,
    const struct timespec *restrict abstime);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>pthread_rwlock_timedrdlock</i>() function shall apply a read lock to the read-write lock referenced by <i>rwlock</i> as in the <i>pthread_rwlock_rdlock</i>() function. However, if the lock cannot be acquired without waiting for other threads to unlock the lock, this wait shall be terminated when the specified timeout expires. The timeout shall expire when the absolute time specified by <i>abstime</i> passes, as measured by the clock on which timeouts are based (that is, when the value of that clock equals or exceeds <i>abstime</i>), or if the absolute time specified by <i>abstime</i> has already been passed at the time of the call.</p>
<p>The timeout shall be based on the CLOCK_REALTIME clock. The resolution of the timeout shall be the resolution of the CLOCK_REALTIME clock. The <b>timespec</b> data type is defined in the <i>&lt;time.h&gt;</i> header. Under no circumstances shall the function fail with a timeout if the lock can be acquired immediately. The validity of the <i>abstime</i> parameter need not be checked if the lock can be immediately acquired.</p>
<p>If a signal that causes a signal handler to be executed is delivered to a thread blocked on a read-write lock via a call to <i>pthread_rwlock_timedrdlock</i>(), upon return from the signal handler the thread shall resume waiting for the lock as if it was not interrupted.</p>
<p>The calling thread may deadlock if at the time the call is made it holds a write lock on <i>rwlock</i>. The results are undefined if this function is called with an uninitialized read-write lock.</p> <h2>RETURN VALUE</h2>
<p>The <i>pthread_rwlock_timedrdlock</i>() function shall return zero if the lock for reading on the read-write lock object referenced by <i>rwlock</i> is acquired. Otherwise, an error number shall be returned to indicate the error.</p> <h2>ERRORS</h2>
<p>The <i>pthread_rwlock_timedrdlock</i>() function shall fail if:</p>
<dl> 
<dt><b>ETIMEDOUT</b></dt> 
<dd>The lock could not be acquired before the specified timeout expired.</dd>
</dl>
<p>The <i>pthread_rwlock_timedrdlock</i>() function may fail if:</p>
<dl> 
<dt><b>EAGAIN</b></dt> 
<dd>The read lock could not be acquired because the maximum number of read locks for lock would be exceeded.</dd> 
<dt><b>EDEADLK</b></dt> 
<dd>A deadlock condition was detected or the calling thread already holds a write lock on <i>rwlock</i>.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The <i>abstime</i> nanosecond value is less than zero or greater than or equal to 1000 million.</dd>
</dl>
<p>This function shall not return an error code of <b>[EINTR]</b>.</p>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>Applications using this function may be subject to priority inversion, as discussed in the Base Definitions volume of POSIX.1‐2017, <i>Section 3.291</i>, <i>Priority Inversion</i>.</p> <h2>RATIONALE</h2>
<p>If an implementation detects that the value specified by the <i>rwlock</i> argument to <i>pthread_rwlock_timedrdlock</i>() does not refer to an initialized read-write lock object, it is recommended that the function should fail and report an <b>[EINVAL]</b> error.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>pthread_rwlock_destroy</i>()</i>, <i><i>pthread_rwlock_rdlock</i>()</i>, <i><i>pthread_rwlock_timedwrlock</i>()</i>, <i><i>pthread_rwlock_trywrlock</i>()</i>, <i><i>pthread_rwlock_unlock</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i>Section 3.291</i>, <i>Priority Inversion</i>, <i>Section 4.12</i>, <i>Memory Synchronization</i>, <i><b>&lt;pthread.h&gt;</b></i>, <i><b>&lt;time.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>

---
title: "pthread_rwlock_rdlock(3)"
name: "pthread_rwlock_rdlock"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pthread_rwlock_rdlock/"
description: "pthread_rwlock_rdlock, pthread_rwlock_tryrdlock – lock a read-write lock object for reading"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>pthread_rwlock_rdlock, pthread_rwlock_tryrdlock – lock a read-write lock object for reading</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pthread.h&gt;
int pthread_rwlock_rdlock(pthread_rwlock_t *rwlock);
int pthread_rwlock_tryrdlock(pthread_rwlock_t *rwlock);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>pthread_rwlock_rdlock</i>() function shall apply a read lock to the read-write lock referenced by <i>rwlock</i>. The calling thread acquires the read lock if a writer does not hold the lock and there are no writers blocked on the lock.</p>
<p>If the Thread Execution Scheduling option is supported, and the threads involved in the lock are executing with the scheduling policies SCHED_FIFO or SCHED_RR, the calling thread shall not acquire the lock if a writer holds the lock or if writers of higher or equal priority are blocked on the lock; otherwise, the calling thread shall acquire the lock.</p>
<p>If the Thread Execution Scheduling option is supported, and the threads involved in the lock are executing with the SCHED_SPORADIC scheduling policy, the calling thread shall not acquire the lock if a writer holds the lock or if writers of higher or equal priority are blocked on the lock; otherwise, the calling thread shall acquire the lock.</p>
<p>If the Thread Execution Scheduling option is not supported, it is implementation-defined whether the calling thread acquires the lock when a writer does not hold the lock and there are writers blocked on the lock. If a writer holds the lock, the calling thread shall not acquire the read lock. If the read lock is not acquired, the calling thread shall block until it can acquire the lock. The calling thread may deadlock if at the time the call is made it holds a write lock.</p>
<p>A thread may hold multiple concurrent read locks on <i>rwlock</i> (that is, successfully call the <i>pthread_rwlock_rdlock</i>() function <i>n</i> times). If so, the application shall ensure that the thread performs matching unlocks (that is, it calls the <i>pthread_rwlock_unlock</i>() function <i>n</i> times).</p>
<p>The maximum number of simultaneous read locks that an implementation guarantees can be applied to a read-write lock shall be implementation-defined. The <i>pthread_rwlock_rdlock</i>() function may fail if this maximum would be exceeded.</p>
<p>The <i>pthread_rwlock_tryrdlock</i>() function shall apply a read lock as in the <i>pthread_rwlock_rdlock</i>() function, with the exception that the function shall fail if the equivalent <i>pthread_rwlock_rdlock</i>() call would have blocked the calling thread. In no case shall the <i>pthread_rwlock_tryrdlock</i>() function ever block; it always either acquires the lock or fails and returns immediately.</p>
<p>Results are undefined if any of these functions are called with an uninitialized read-write lock.</p>
<p>If a signal is delivered to a thread waiting for a read-write lock for reading, upon return from the signal handler the thread resumes waiting for the read-write lock for reading as if it was not interrupted.</p> <h2>RETURN VALUE</h2>
<p>If successful, the <i>pthread_rwlock_rdlock</i>() function shall return zero; otherwise, an error number shall be returned to indicate the error.</p>
<p>The <i>pthread_rwlock_tryrdlock</i>() function shall return zero if the lock for reading on the read-write lock object referenced by <i>rwlock</i> is acquired. Otherwise, an error number shall be returned to indicate the error.</p> <h2>ERRORS</h2>
<p>The <i>pthread_rwlock_tryrdlock</i>() function shall fail if:</p>
<dl> 
<dt><b>EBUSY</b></dt> 
<dd>The read-write lock could not be acquired for reading because a writer holds the lock or a writer with the appropriate priority was blocked on it.</dd>
</dl>
<p>The <i>pthread_rwlock_rdlock</i>() and <i>pthread_rwlock_tryrdlock</i>() functions may fail if:</p>
<dl> 
<dt><b>EAGAIN</b></dt> 
<dd>The read lock could not be acquired because the maximum number of read locks for <i>rwlock</i> has been exceeded.</dd>
</dl>
<p>The <i>pthread_rwlock_rdlock</i>() function may fail if:</p>
<dl> 
<dt><b>EDEADLK</b></dt> 
<dd>A deadlock condition was detected or the current thread already owns the read-write lock for writing.</dd>
</dl>
<p>These functions shall not return an error code of <b>[EINTR]</b>.</p>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>Applications using these functions may be subject to priority inversion, as discussed in the Base Definitions volume of POSIX.1‐2017, <i>Section 3.291</i>, <i>Priority Inversion</i>.</p> <h2>RATIONALE</h2>
<p>If an implementation detects that the value specified by the <i>rwlock</i> argument to <i>pthread_rwlock_rdlock</i>() or <i>pthread_rwlock_tryrdlock</i>() does not refer to an initialized read-write lock object, it is recommended that the function should fail and report an <b>[EINVAL]</b> error.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>pthread_rwlock_destroy</i>()</i>, <i><i>pthread_rwlock_timedrdlock</i>()</i>, <i><i>pthread_rwlock_timedwrlock</i>()</i>, <i><i>pthread_rwlock_trywrlock</i>()</i>, <i><i>pthread_rwlock_unlock</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i>Section 3.291</i>, <i>Priority Inversion</i>, <i>Section 4.12</i>, <i>Memory Synchronization</i>, <i><b>&lt;pthread.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>

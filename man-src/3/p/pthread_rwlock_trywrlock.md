---
title: "pthread_rwlock_trywrlock(3)"
name: "pthread_rwlock_trywrlock"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pthread_rwlock_trywrlock/"
description: "pthread_rwlock_trywrlock, pthread_rwlock_wrlock – lock a read-write lock object for writing"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>pthread_rwlock_trywrlock, pthread_rwlock_wrlock – lock a read-write lock object for writing</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pthread.h&gt;
int pthread_rwlock_trywrlock(pthread_rwlock_t *rwlock);
int pthread_rwlock_wrlock(pthread_rwlock_t *rwlock);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>pthread_rwlock_trywrlock</i>() function shall apply a write lock like the <i>pthread_rwlock_wrlock</i>() function, with the exception that the function shall fail if any thread currently holds <i>rwlock</i> (for reading or writing).</p>
<p>The <i>pthread_rwlock_wrlock</i>() function shall apply a write lock to the read-write lock referenced by <i>rwlock</i>. The calling thread shall acquire the write lock if no thread (reader or writer) holds the read-write lock <i>rwlock</i>. Otherwise, if another thread holds the read-write lock <i>rwlock</i>, the calling thread shall block until it can acquire the lock. If a deadlock condition occurs or the calling thread already owns the read-write lock for writing or reading, the call shall either deadlock or return <b>[EDEADLK]</b>.</p>
<p>Results are undefined if any of these functions are called with an uninitialized read-write lock.</p>
<p>If a signal is delivered to a thread waiting for a read-write lock for writing, upon return from the signal handler the thread resumes waiting for the read-write lock for writing as if it was not interrupted.</p> <h2>RETURN VALUE</h2>
<p>The <i>pthread_rwlock_trywrlock</i>() function shall return zero if the lock for writing on the read-write lock object referenced by <i>rwlock</i> is acquired. Otherwise, an error number shall be returned to indicate the error.</p>
<p>If successful, the <i>pthread_rwlock_wrlock</i>() function shall return zero; otherwise, an error number shall be returned to indicate the error.</p> <h2>ERRORS</h2>
<p>The <i>pthread_rwlock_trywrlock</i>() function shall fail if:</p>
<dl> 
<dt><b>EBUSY</b></dt> 
<dd>The read-write lock could not be acquired for writing because it was already locked for reading or writing.</dd>
</dl>
<p>The <i>pthread_rwlock_wrlock</i>() function may fail if:</p>
<dl> 
<dt><b>EDEADLK</b></dt> 
<dd>A deadlock condition was detected or the current thread already owns the read-write lock for writing or reading.</dd>
</dl>
<p>These functions shall not return an error code of <b>[EINTR]</b>.</p>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>Applications using these functions may be subject to priority inversion, as discussed in the Base Definitions volume of POSIX.1‐2017, <i>Section 3.291</i>, <i>Priority Inversion</i>.</p> <h2>RATIONALE</h2>
<p>If an implementation detects that the value specified by the <i>rwlock</i> argument to <i>pthread_rwlock_trywrlock</i>() or <i>pthread_rwlock_wrlock</i>() does not refer to an initialized read-write lock object, it is recommended that the function should fail and report an <b>[EINVAL]</b> error.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>pthread_rwlock_destroy</i>()</i>, <i><i>pthread_rwlock_rdlock</i>()</i>, <i><i>pthread_rwlock_timedrdlock</i>()</i>, <i><i>pthread_rwlock_timedwrlock</i>()</i>, <i><i>pthread_rwlock_unlock</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i>Section 3.291</i>, <i>Priority Inversion</i>, <i>Section 4.12</i>, <i>Memory Synchronization</i>, <i><b>&lt;pthread.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>

---
title: "pthread_rwlock_destroy(3)"
name: "pthread_rwlock_destroy"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pthread_rwlock_destroy/"
description: "pthread_rwlock_destroy, pthread_rwlock_init – destroy and initialize a read-write lock object"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>pthread_rwlock_destroy, pthread_rwlock_init – destroy and initialize a read-write lock object</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pthread.h&gt;
int pthread_rwlock_destroy(pthread_rwlock_t *rwlock);
int pthread_rwlock_init(pthread_rwlock_t *restrict rwlock,
    const pthread_rwlockattr_t *restrict attr);
pthread_rwlock_t rwlock = PTHREAD_RWLOCK_INITIALIZER;</code></pre><h2>DESCRIPTION</h2>
<p>The <i>pthread_rwlock_destroy</i>() function shall destroy the read-write lock object referenced by <i>rwlock</i> and release any resources used by the lock. The effect of subsequent use of the lock is undefined until the lock is reinitialized by another call to <i>pthread_rwlock_init</i>(). An implementation may cause <i>pthread_rwlock_destroy</i>() to set the object referenced by <i>rwlock</i> to an invalid value. Results are undefined if <i>pthread_rwlock_destroy</i>() is called when any thread holds <i>rwlock</i>. Attempting to destroy an uninitialized read-write lock results in undefined behavior.</p>
<p>The <i>pthread_rwlock_init</i>() function shall allocate any resources required to use the read-write lock referenced by <i>rwlock</i> and initializes the lock to an unlocked state with attributes referenced by <i>attr</i>. If <i>attr</i> is NULL, the default read-write lock attributes shall be used; the effect is the same as passing the address of a default read-write lock attributes object. Once initialized, the lock can be used any number of times without being reinitialized. Results are undefined if <i>pthread_rwlock_init</i>() is called specifying an already initialized read-write lock. Results are undefined if a read-write lock is used without first being initialized.</p>
<p>If the <i>pthread_rwlock_init</i>() function fails, <i>rwlock</i> shall not be initialized and the contents of <i>rwlock</i> are undefined.</p>
<p>See <i>Section 2.9.9</i>, <i>Synchronization Object Copies and Alternative Mappings</i> for further requirements.</p>
<p>In cases where default read-write lock attributes are appropriate, the macro PTHREAD_RWLOCK_INITIALIZER can be used to initialize read-write locks. The effect shall be equivalent to dynamic initialization by a call to <i>pthread_rwlock_init</i>() with the <i>attr</i> parameter specified as NULL, except that no error checks are performed.</p>
<p>The behavior is undefined if the value specified by the <i>attr</i> argument to <i>pthread_rwlock_init</i>() does not refer to an initialized read-write lock attributes object.</p> <h2>RETURN VALUE</h2>
<p>If successful, the <i>pthread_rwlock_destroy</i>() and <i>pthread_rwlock_init</i>() functions shall return zero; otherwise, an error number shall be returned to indicate the error.</p> <h2>ERRORS</h2>
<p>The <i>pthread_rwlock_init</i>() function shall fail if:</p>
<dl> 
<dt><b>EAGAIN</b></dt> 
<dd>The system lacked the necessary resources (other than memory) to initialize another read-write lock.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient memory exists to initialize the read-write lock.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The caller does not have the privilege to perform the operation.</dd>
</dl>
<p>These functions shall not return an error code of <b>[EINTR]</b>.</p>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>Applications using these and related read-write lock functions may be subject to priority inversion, as discussed in the Base Definitions volume of POSIX.1‐2017, <i>Section 3.291</i>, <i>Priority Inversion</i>.</p> <h2>RATIONALE</h2>
<p>If an implementation detects that the value specified by the <i>rwlock</i> argument to <i>pthread_rwlock_destroy</i>() does not refer to an initialized read-write lock object, it is recommended that the function should fail and report an <b>[EINVAL]</b> error.</p>
<p>If an implementation detects that the value specified by the <i>attr</i> argument to <i>pthread_rwlock_init</i>() does not refer to an initialized read-write lock attributes object, it is recommended that the function should fail and report an <b>[EINVAL]</b> error.</p>
<p>If an implementation detects that the value specified by the <i>rwlock</i> argument to <i>pthread_rwlock_destroy</i>() or <i>pthread_rwlock_init</i>() refers to a locked read-write lock object, or detects that the value specified by the <i>rwlock</i> argument to <i>pthread_rwlock_init</i>() refers to an already initialized read-write lock object, it is recommended that the function should fail and report an <b>[EBUSY]</b> error.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>pthread_rwlock_rdlock</i>()</i>, <i><i>pthread_rwlock_timedrdlock</i>()</i>, <i><i>pthread_rwlock_timedwrlock</i>()</i>, <i><i>pthread_rwlock_trywrlock</i>()</i>, <i><i>pthread_rwlock_unlock</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i>Section 3.291</i>, <i>Priority Inversion</i>, <i><b>&lt;pthread.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>

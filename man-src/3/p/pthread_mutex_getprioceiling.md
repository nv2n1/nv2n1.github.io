---
title: "pthread_mutex_getprioceiling(3)"
name: "pthread_mutex_getprioceiling"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pthread_mutex_getprioceiling/"
description: "pthread_mutex_getprioceiling, pthread_mutex_setprioceiling – get and set the priority ceiling of a mutex (REALTIME THREADS)"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>pthread_mutex_getprioceiling, pthread_mutex_setprioceiling – get and set the priority ceiling of a mutex (<b>REALTIME THREADS</b>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pthread.h&gt;
int pthread_mutex_getprioceiling(const pthread_mutex_t *restrict mutex,
    int *restrict prioceiling);
int pthread_mutex_setprioceiling(pthread_mutex_t *restrict mutex,
    int prioceiling, int *restrict old_ceiling);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>pthread_mutex_getprioceiling</i>() function shall return the current priority ceiling of the mutex.</p>
<p>The <i>pthread_mutex_setprioceiling</i>() function shall attempt to lock the mutex as if by a call to <i>pthread_mutex_lock</i>(), except that the process of locking the mutex need not adhere to the priority protect protocol. On acquiring the mutex it shall change the mutex's priority ceiling and then release the mutex as if by a call to <i>pthread_mutex_unlock</i>(). When the change is successful, the previous value of the priority ceiling shall be returned in <i>old_ceiling</i>.</p>
<p>If the <i>pthread_mutex_setprioceiling</i>() function fails, the mutex priority ceiling shall not be changed.</p> <h2>RETURN VALUE</h2>
<p>If successful, the <i>pthread_mutex_getprioceiling</i>() and <i>pthread_mutex_setprioceiling</i>() functions shall return zero; otherwise, an error number shall be returned to indicate the error.</p> <h2>ERRORS</h2>
<p>These functions shall fail if:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The protocol attribute of <i>mutex</i> is PTHREAD_PRIO_NONE.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The implementation requires appropriate privileges to perform the operation and the caller does not have appropriate privileges.</dd>
</dl>
<p>The <i>pthread_mutex_setprioceiling</i>() function shall fail if:</p>
<dl> 
<dt><b>EAGAIN</b></dt> 
<dd>The mutex could not be acquired because the maximum number of recursive locks for <i>mutex</i> has been exceeded.</dd> 
<dt><b>EDEADLK</b></dt> 
<dd>The mutex type is PTHREAD_MUTEX_ERRORCHECK and the current thread already owns the mutex.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The mutex was created with the protocol attribute having the value PTHREAD_PRIO_PROTECT and the calling thread's priority is higher than the mutex's current priority ceiling, and the implementation adheres to the priority protect protocol in the process of locking the mutex.</dd> 
<dt><b>ENOTRECOVERABLE</b></dt> 
<dd>The mutex is a robust mutex and the state protected by the mutex is not recoverable.</dd> 
<dt><b>EOWNERDEAD</b></dt> 
<dd>The mutex is a robust mutex and the process containing the previous owning thread terminated while holding the mutex lock. The mutex lock shall be acquired by the calling thread and it is up to the new owner to make the state consistent (see <i><i>pthread_mutex_lock</i>()</i>).</dd>
</dl>
<p>The <i>pthread_mutex_setprioceiling</i>() function may fail if:</p>
<dl> 
<dt><b>EDEADLK</b></dt> 
<dd>A deadlock condition was detected.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The priority requested by <i>prioceiling</i> is out of range.</dd> 
<dt><b>EOWNERDEAD</b></dt> 
<dd>The mutex is a robust mutex and the previous owning thread terminated while holding the mutex lock. The mutex lock shall be acquired by the calling thread and it is up to the new owner to make the state consistent (see <i><i>pthread_mutex_lock</i>()</i>).</dd>
</dl>
<p>These functions shall not return an error code of <b>[EINTR]</b>.</p>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>pthread_mutex_destroy</i>()</i>, <i><i>pthread_mutex_lock</i>()</i>, <i><i>pthread_mutex_timedlock</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;pthread.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>

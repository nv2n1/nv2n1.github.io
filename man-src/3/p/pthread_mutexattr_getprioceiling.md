---
title: "pthread_mutexattr_getprioceiling(3)"
name: "pthread_mutexattr_getprioceiling"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pthread_mutexattr_getprioceiling/"
description: "pthread_mutexattr_getprioceiling, pthread_mutexattr_setprioceiling – get and set the prioceiling attribute of the mutex attributes object (REALTIME THREADS)"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>pthread_mutexattr_getprioceiling, pthread_mutexattr_setprioceiling – get and set the prioceiling attribute of the mutex attributes object (<b>REALTIME THREADS</b>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pthread.h&gt;
int pthread_mutexattr_getprioceiling(const pthread_mutexattr_t
    *restrict attr, int *restrict prioceiling);
int pthread_mutexattr_setprioceiling(pthread_mutexattr_t *attr,
    int prioceiling);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>pthread_mutexattr_getprioceiling</i>() and <i>pthread_mutexattr_setprioceiling</i>() functions, respectively, shall get and set the priority ceiling attribute of a mutex attributes object pointed to by <i>attr</i> which was previously created by the function <i>pthread_mutexattr_init</i>().</p>
<p>The <i>prioceiling</i> attribute contains the priority ceiling of initialized mutexes. The values of <i>prioceiling</i> are within the maximum range of priorities defined by SCHED_FIFO.</p>
<p>The <i>prioceiling</i> attribute defines the priority ceiling of initialized mutexes, which is the minimum priority level at which the critical section guarded by the mutex is executed. In order to avoid priority inversion, the priority ceiling of the mutex shall be set to a priority higher than or equal to the highest priority of all the threads that may lock that mutex. The values of <i>prioceiling</i> are within the maximum range of priorities defined under the SCHED_FIFO scheduling policy.</p>
<p>The behavior is undefined if the value specified by the <i>attr</i> argument to <i>pthread_mutexattr_getprioceiling</i>() or <i>pthread_mutexattr_setprioceiling</i>() does not refer to an initialized mutex attributes object.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, the <i>pthread_mutexattr_getprioceiling</i>() and <i>pthread_mutexattr_setprioceiling</i>() functions shall return zero; otherwise, an error number shall be returned to indicate the error.</p> <h2>ERRORS</h2>
<p>These functions may fail if:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The value specified by <i>prioceiling</i> is invalid.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The caller does not have the privilege to perform the operation.</dd>
</dl>
<p>These functions shall not return an error code of <b>[EINTR]</b>.</p>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>If an implementation detects that the value specified by the <i>attr</i> argument to <i>pthread_mutexattr_getprioceiling</i>() or <i>pthread_mutexattr_setprioceiling</i>() does not refer to an initialized mutex attributes object, it is recommended that the function should fail and report an <b>[EINVAL]</b> error.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>pthread_cond_destroy</i>()</i>, <i><i>pthread_create</i>()</i>, <i><i>pthread_mutex_destroy</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;pthread.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>

---
title: "pthread_mutexattr_getprotocol(3)"
name: "pthread_mutexattr_getprotocol"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pthread_mutexattr_getprotocol/"
description: "pthread_mutexattr_getprotocol, pthread_mutexattr_setprotocol – get and set the protocol attribute of the mutex attributes object (REALTIME THREADS)"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>pthread_mutexattr_getprotocol, pthread_mutexattr_setprotocol – get and set the protocol attribute of the mutex attributes object (<b>REALTIME THREADS</b>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pthread.h&gt;
int pthread_mutexattr_getprotocol(const pthread_mutexattr_t
    *restrict attr, int *restrict protocol);
int pthread_mutexattr_setprotocol(pthread_mutexattr_t *attr,
    int protocol);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>pthread_mutexattr_getprotocol</i>() and <i>pthread_mutexattr_setprotocol</i>() functions, respectively, shall get and set the protocol attribute of a mutex attributes object pointed to by <i>attr</i> which was previously created by the function <i>pthread_mutexattr_init</i>().</p>
<p>The <i>protocol</i> attribute defines the protocol to be followed in utilizing mutexes. The value of <i>protocol</i> may be one of:</p>

<pre>PTHREAD_PRIO_INHERIT
PTHREAD_PRIO_NONE
PTHREAD_PRIO_PROTECT</pre>
<p>which are defined in the <i>&lt;pthread.h&gt;</i> header. The default value of the attribute shall be PTHREAD_PRIO_NONE.</p>
<p>When a thread owns a mutex with the PTHREAD_PRIO_NONE <i>protocol</i> attribute, its priority and scheduling shall not be affected by its mutex ownership.</p>
<p>When a thread is blocking higher priority threads because of owning one or more robust mutexes with the PTHREAD_PRIO_INHERIT <i>protocol</i> attribute, it shall execute at the higher of its priority or the priority of the highest priority thread waiting on any of the robust mutexes owned by this thread and initialized with this protocol.</p>
<p>When a thread is blocking higher priority threads because of owning one or more non-robust mutexes with the PTHREAD_PRIO_INHERIT <i>protocol</i> attribute, it shall execute at the higher of its priority or the priority of the highest priority thread waiting on any of the non-robust mutexes owned by this thread and initialized with this protocol.</p>
<p>When a thread owns one or more robust mutexes initialized with the PTHREAD_PRIO_PROTECT protocol, it shall execute at the higher of its priority or the highest of the priority ceilings of all the robust mutexes owned by this thread and initialized with this attribute, regardless of whether other threads are blocked on any of these robust mutexes or not.</p>
<p>When a thread owns one or more non-robust mutexes initialized with the PTHREAD_PRIO_PROTECT protocol, it shall execute at the higher of its priority or the highest of the priority ceilings of all the non-robust mutexes owned by this thread and initialized with this attribute, regardless of whether other threads are blocked on any of these non-robust mutexes or not.</p>
<p>While a thread is holding a mutex which has been initialized with the PTHREAD_PRIO_INHERIT or PTHREAD_PRIO_PROTECT protocol attributes, it shall not be subject to being moved to the tail of the scheduling queue at its priority in the event that its original priority is changed, such as by a call to <i>sched_setparam</i>(). Likewise, when a thread unlocks a mutex that has been initialized with the PTHREAD_PRIO_INHERIT or PTHREAD_PRIO_PROTECT protocol attributes, it shall not be subject to being moved to the tail of the scheduling queue at its priority in the event that its original priority is changed.</p>
<p>If a thread simultaneously owns several mutexes initialized with different protocols, it shall execute at the highest of the priorities that it would have obtained by each of these protocols.</p>
<p>When a thread makes a call to <i>pthread_mutex_lock</i>(), the mutex was initialized with the protocol attribute having the value PTHREAD_PRIO_INHERIT, when the calling thread is blocked because the mutex is owned by another thread, that owner thread shall inherit the priority level of the calling thread as long as it continues to own the mutex. The implementation shall update its execution priority to the maximum of its assigned priority and all its inherited priorities. Furthermore, if this owner thread itself becomes blocked on another mutex with the <i>protocol</i> attribute having the value PTHREAD_PRIO_INHERIT, the same priority inheritance effect shall be propagated to this other owner thread, in a recursive manner.</p>
<p>The behavior is undefined if the value specified by the <i>attr</i> argument to <i>pthread_mutexattr_getprotocol</i>() or <i>pthread_mutexattr_setprotocol</i>() does not refer to an initialized mutex attributes object.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, the <i>pthread_mutexattr_getprotocol</i>() and <i>pthread_mutexattr_setprotocol</i>() functions shall return zero; otherwise, an error number shall be returned to indicate the error.</p> <h2>ERRORS</h2>
<p>The <i>pthread_mutexattr_setprotocol</i>() function shall fail if:</p>
<dl> 
<dt><b>ENOTSUP</b></dt> 
<dd>The value specified by <i>protocol</i> is an unsupported value.</dd>
</dl>
<p>The <i>pthread_mutexattr_getprotocol</i>() and <i>pthread_mutexattr_setprotocol</i>() functions may fail if:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The value specified by <i>protocol</i> is invalid.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The caller does not have the privilege to perform the operation.</dd>
</dl>
<p>These functions shall not return an error code of <b>[EINTR]</b>.</p>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>If an implementation detects that the value specified by the <i>attr</i> argument to <i>pthread_mutexattr_getprotocol</i>() or <i>pthread_mutexattr_setprotocol</i>() does not refer to an initialized mutex attributes object, it is recommended that the function should fail and report an <b>[EINVAL]</b> error.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>pthread_cond_destroy</i>()</i>, <i><i>pthread_create</i>()</i>, <i><i>pthread_mutex_destroy</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;pthread.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>

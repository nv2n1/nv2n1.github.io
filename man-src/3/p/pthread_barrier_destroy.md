---
title: "pthread_barrier_destroy(3)"
name: "pthread_barrier_destroy"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pthread_barrier_destroy/"
description: "pthread_barrier_destroy, pthread_barrier_init – destroy and initialize a barrier object"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>pthread_barrier_destroy, pthread_barrier_init – destroy and initialize a barrier object</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pthread.h&gt;
int pthread_barrier_destroy(pthread_barrier_t *barrier);
int pthread_barrier_init(pthread_barrier_t *restrict barrier,
    const pthread_barrierattr_t *restrict attr, unsigned count);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>pthread_barrier_destroy</i>() function shall destroy the barrier referenced by <i>barrier</i> and release any resources used by the barrier. The effect of subsequent use of the barrier is undefined until the barrier is reinitialized by another call to <i>pthread_barrier_init</i>(). An implementation may use this function to set <i>barrier</i> to an invalid value. The results are undefined if <i>pthread_barrier_destroy</i>() is called when any thread is blocked on the barrier, or if this function is called with an uninitialized barrier.</p>
<p>The <i>pthread_barrier_init</i>() function shall allocate any resources required to use the barrier referenced by <i>barrier</i> and shall initialize the barrier with attributes referenced by <i>attr</i>. If <i>attr</i> is NULL, the default barrier attributes shall be used; the effect is the same as passing the address of a default barrier attributes object. The results are undefined if <i>pthread_barrier_init</i>() is called when any thread is blocked on the barrier (that is, has not returned from the <i>pthread_barrier_wait</i>() call). The results are undefined if a barrier is used without first being initialized. The results are undefined if <i>pthread_barrier_init</i>() is called specifying an already initialized barrier.</p>
<p>The <i>count</i> argument specifies the number of threads that must call <i>pthread_barrier_wait</i>() before any of them successfully return from the call. The value specified by <i>count</i> must be greater than zero.</p>
<p>If the <i>pthread_barrier_init</i>() function fails, the barrier shall not be initialized and the contents of <i>barrier</i> are undefined.</p>
<p>See <i>Section 2.9.9</i>, <i>Synchronization Object Copies and Alternative Mappings</i> for further requirements.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, these functions shall return zero; otherwise, an error number shall be returned to indicate the error.</p> <h2>ERRORS</h2>
<p>The <i>pthread_barrier_init</i>() function shall fail if:</p>
<dl> 
<dt><b>EAGAIN</b></dt> 
<dd>The system lacks the necessary resources to initialize another barrier.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The value specified by <i>count</i> is equal to zero.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient memory exists to initialize the barrier.</dd>
</dl>
<p>These functions shall not return an error code of <b>[EINTR]</b>.</p>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>If an implementation detects that the value specified by the <i>barrier</i> argument to <i>pthread_barrier_destroy</i>() does not refer to an initialized barrier object, it is recommended that the function should fail and report an <b>[EINVAL]</b> error.</p>
<p>If an implementation detects that the value specified by the <i>attr</i> argument to <i>pthread_barrier_init</i>() does not refer to an initialized barrier attributes object, it is recommended that the function should fail and report an <b>[EINVAL]</b> error.</p>
<p>If an implementation detects that the value specified by the <i>barrier</i> argument to <i>pthread_barrier_destroy</i>() or <i>pthread_barrier_init</i>() refers to a barrier that is in use (for example, in a <i>pthread_barrier_wait</i>() call) by another thread, or detects that the value specified by the <i>barrier</i> argument to <i>pthread_barrier_init</i>() refers to an already initialized barrier object, it is recommended that the function should fail and report an <b>[EBUSY]</b> error.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>pthread_barrier_wait</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;pthread.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>

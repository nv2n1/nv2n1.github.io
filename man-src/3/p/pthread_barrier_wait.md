---
title: "pthread_barrier_wait(3)"
name: "pthread_barrier_wait"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pthread_barrier_wait/"
description: "pthread_barrier_wait – synchronize at a barrier"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>pthread_barrier_wait – synchronize at a barrier</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pthread.h&gt;
int pthread_barrier_wait(pthread_barrier_t *barrier);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>pthread_barrier_wait</i>() function shall synchronize participating threads at the barrier referenced by <i>barrier</i>. The calling thread shall block until the required number of threads have called <i>pthread_barrier_wait</i>() specifying the barrier.</p>
<p>When the required number of threads have called <i>pthread_barrier_wait</i>() specifying the barrier, the constant PTHREAD_BARRIER_SERIAL_THREAD shall be returned to one unspecified thread and zero shall be returned to each of the remaining threads. At this point, the barrier shall be reset to the state it had as a result of the most recent <i>pthread_barrier_init</i>() function that referenced it.</p>
<p>The constant PTHREAD_BARRIER_SERIAL_THREAD is defined in <i>&lt;pthread.h&gt;</i> and its value shall be distinct from any other value returned by <i>pthread_barrier_wait</i>().</p>
<p>The results are undefined if this function is called with an uninitialized barrier.</p>
<p>If a signal is delivered to a thread blocked on a barrier, upon return from the signal handler the thread shall resume waiting at the barrier if the barrier wait has not completed (that is, if the required number of threads have not arrived at the barrier during the execution of the signal handler); otherwise, the thread shall continue as normal from the completed barrier wait. Until the thread in the signal handler returns from it, it is unspecified whether other threads may proceed past the barrier once they have all reached it.</p>
<p>A thread that has blocked on a barrier shall not prevent any unblocked thread that is eligible to use the same processing resources from eventually making forward progress in its execution. Eligibility for processing resources shall be determined by the scheduling policy.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, the <i>pthread_barrier_wait</i>() function shall return PTHREAD_BARRIER_SERIAL_THREAD for a single (arbitrary) thread synchronized at the barrier and zero for each of the other threads. Otherwise, an error number shall be returned to indicate the error.</p> <h2>ERRORS</h2>
<p>This function shall not return an error code of <b>[EINTR]</b>.</p>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>Applications using this function may be subject to priority inversion, as discussed in the Base Definitions volume of POSIX.1‐2017, <i>Section 3.291</i>, <i>Priority Inversion</i>.</p> <h2>RATIONALE</h2>
<p>If an implementation detects that the value specified by the <i>barrier</i> argument to <i>pthread_barrier_wait</i>() does not refer to an initialized barrier object, it is recommended that the function should fail and report an <b>[EINVAL]</b> error.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>pthread_barrier_destroy</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i>Section 3.291</i>, <i>Priority Inversion</i>, <i>Section 4.12</i>, <i>Memory Synchronization</i>, <i><b>&lt;pthread.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>

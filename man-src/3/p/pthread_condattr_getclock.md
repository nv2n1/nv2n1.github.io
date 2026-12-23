---
title: "pthread_condattr_getclock(3)"
name: "pthread_condattr_getclock"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pthread_condattr_getclock/"
description: "pthread_condattr_getclock, pthread_condattr_setclock – get and set the clock selection condition variable attribute"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>pthread_condattr_getclock, pthread_condattr_setclock – get and set the clock selection condition variable attribute</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pthread.h&gt;
int pthread_condattr_getclock(const pthread_condattr_t *restrict attr,
    clockid_t *restrict clock_id);
int pthread_condattr_setclock(pthread_condattr_t *attr,
    clockid_t clock_id);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>pthread_condattr_getclock</i>() function shall obtain the value of the <i>clock</i> attribute from the attributes object referenced by <i>attr</i>.</p>
<p>The <i>pthread_condattr_setclock</i>() function shall set the <i>clock</i> attribute in an initialized attributes object referenced by <i>attr</i>. If <i>pthread_condattr_setclock</i>() is called with a <i>clock_id</i> argument that refers to a CPU-time clock, the call shall fail.</p>
<p>The <i>clock</i> attribute is the clock ID of the clock that shall be used to measure the timeout service of <i>pthread_cond_timedwait</i>(). The default value of the <i>clock</i> attribute shall refer to the system clock.</p>
<p>The behavior is undefined if the value specified by the <i>attr</i> argument to <i>pthread_condattr_getclock</i>() or <i>pthread_condattr_setclock</i>() does not refer to an initialized condition variable attributes object.</p> <h2>RETURN VALUE</h2>
<p>If successful, the <i>pthread_condattr_getclock</i>() function shall return zero and store the value of the clock attribute of <i>attr</i> into the object referenced by the <i>clock_id</i> argument. Otherwise, an error number shall be returned to indicate the error.</p>
<p>If successful, the <i>pthread_condattr_setclock</i>() function shall return zero; otherwise, an error number shall be returned to indicate the error.</p> <h2>ERRORS</h2>
<p>The <i>pthread_condattr_setclock</i>() function may fail if:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The value specified by <i>clock_id</i> does not refer to a known clock, or is a CPU-time clock.</dd>
</dl>
<p>These functions shall not return an error code of <b>[EINTR]</b>.</p>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>If an implementation detects that the value specified by the <i>attr</i> argument to <i>pthread_condattr_getclock</i>() or <i>pthread_condattr_setclock</i>() does not refer to an initialized condition variable attributes object, it is recommended that the function should fail and report an <b>[EINVAL]</b> error.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>pthread_cond_destroy</i>()</i>, <i><i>pthread_cond_timedwait</i>()</i>, <i><i>pthread_condattr_destroy</i>()</i>, <i><i>pthread_condattr_getpshared</i>()</i>, <i><i>pthread_create</i>()</i>, <i><i>pthread_mutex_destroy</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;pthread.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>

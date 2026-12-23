---
title: "pthread_barrierattr_destroy(3)"
name: "pthread_barrierattr_destroy"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pthread_barrierattr_destroy/"
description: "pthread_barrierattr_destroy, pthread_barrierattr_init – destroy and initialize the barrier attributes object"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>pthread_barrierattr_destroy, pthread_barrierattr_init – destroy and initialize the barrier attributes object</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pthread.h&gt;
int pthread_barrierattr_destroy(pthread_barrierattr_t *attr);
int pthread_barrierattr_init(pthread_barrierattr_t *attr);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>pthread_barrierattr_destroy</i>() function shall destroy a barrier attributes object. A destroyed <i>attr</i> attributes object can be reinitialized using <i>pthread_barrierattr_init</i>(); the results of otherwise referencing the object after it has been destroyed are undefined. An implementation may cause <i>pthread_barrierattr_destroy</i>() to set the object referenced by <i>attr</i> to an invalid value.</p>
<p>The <i>pthread_barrierattr_init</i>() function shall initialize a barrier attributes object <i>attr</i> with the default value for all of the attributes defined by the implementation.</p>
<p>If <i>pthread_barrierattr_init</i>() is called specifying an already initialized <i>attr</i> attributes object, the results are undefined.</p>
<p>After a barrier attributes object has been used to initialize one or more barriers, any function affecting the attributes object (including destruction) shall not affect any previously initialized barrier.</p>
<p>The behavior is undefined if the value specified by the <i>attr</i> argument to <i>pthread_barrierattr_destroy</i>() does not refer to an initialized barrier attributes object.</p> <h2>RETURN VALUE</h2>
<p>If successful, the <i>pthread_barrierattr_destroy</i>() and <i>pthread_barrierattr_init</i>() functions shall return zero; otherwise, an error number shall be returned to indicate the error.</p> <h2>ERRORS</h2>
<p>The <i>pthread_barrierattr_init</i>() function shall fail if:</p>
<dl> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient memory exists to initialize the barrier attributes object.</dd>
</dl>
<p>These functions shall not return an error code of <b>[EINTR]</b>.</p>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>If an implementation detects that the value specified by the <i>attr</i> argument to <i>pthread_barrierattr_destroy</i>() does not refer to an initialized barrier attributes object, it is recommended that the function should fail and report an <b>[EINVAL]</b> error.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>pthread_barrierattr_getpshared</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;pthread.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>

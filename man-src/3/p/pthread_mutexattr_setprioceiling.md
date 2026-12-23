---
title: "pthread_mutexattr_setprioceiling(3)"
name: "pthread_mutexattr_setprioceiling"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pthread_mutexattr_setprioceiling/"
description: "pthread_mutexattr_setprioceiling – set the prioceiling attribute of the mutex attributes object (REALTIME THREADS)"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>pthread_mutexattr_setprioceiling – set the prioceiling attribute of the mutex attributes object (<b>REALTIME THREADS</b>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pthread.h&gt;
int pthread_mutexattr_setprioceiling(pthread_mutexattr_t *attr,
    int prioceiling);</code></pre><h2>DESCRIPTION</h2>
<p>Refer to <i><i>pthread_mutexattr_getprioceiling</i>()</i>.</p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>

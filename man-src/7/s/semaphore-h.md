---
title: "semaphore.h(7)"
name: "semaphore-h"
section: "7"
letter: "s"
url: "/docs/linux/man/7-semaphore-h/"
description: "semaphore.h – semaphores"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>semaphore.h – semaphores</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;semaphore.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <i>&lt;semaphore.h&gt;</i> header shall define the <b>sem_t</b> type, used in performing semaphore operations. The semaphore may be implemented using a file descriptor, in which case applications are able to open up at least a total of {OPEN_MAX} files and semaphores.</p>
<p>The <i>&lt;semaphore.h&gt;</i> header shall define the symbolic constant SEM_FAILED which shall have type <b>sem_t *</b>.</p>
<p>The following shall be declared as functions and may also be defined as macros. Function prototypes shall be provided.</p>
 <pre>int    sem_close(sem_t *);
int    sem_destroy(sem_t *);
int    sem_getvalue(sem_t *restrict, int *restrict);
int    sem_init(sem_t *, int, unsigned);
sem_t *sem_open(const char *, int, ...);
int    sem_post(sem_t *);
int    sem_timedwait(sem_t *restrict, const struct timespec *restrict);
int    sem_trywait(sem_t *);
int    sem_unlink(const char *);
int    sem_wait(sem_t *);</pre> <p>Inclusion of the <i>&lt;semaphore.h&gt;</i> header may make visible symbols defined in the <i>&lt;fcntl.h&gt;</i> and <i>&lt;time.h&gt;</i> headers.</p>
<p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><b>&lt;fcntl.h&gt;</b></i>, <i><b>&lt;sys_types.h&gt;</b></i>, <i><b>&lt;time.h&gt;</b></i></p>
<p>The System Interfaces volume of POSIX.1‐2017, <i><i>sem_close</i>()</i>, <i><i>sem_destroy</i>()</i>, <i><i>sem_getvalue</i>()</i>, <i><i>sem_init</i>()</i>, <i><i>sem_open</i>()</i>, <i><i>sem_post</i>()</i>, <i><i>sem_timedwait</i>()</i>, <i><i>sem_trywait</i>()</i>, <i><i>sem_unlink</i>()</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>

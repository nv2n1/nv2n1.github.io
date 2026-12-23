---
title: "mqueue.h(7)"
name: "mqueue-h"
section: "7"
letter: "m"
url: "/docs/linux/man/7-mqueue-h/"
description: "mqueue.h – message queues (REALTIME)"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>mqueue.h – message queues (<b>REALTIME</b>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;mqueue.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <i>&lt;mqueue.h&gt;</i> header shall define the <b>mqd_t</b> type, which is used for message queue descriptors. This is not an array type.</p>
<p>The <i>&lt;mqueue.h&gt;</i> header shall define the <b>pthread_attr_t</b>, <b>size_t</b>, and <b>ssize_t</b> types as described in <i>&lt;sys/types.h&gt;</i>.</p>
<p>The <i>&lt;mqueue.h&gt;</i> header shall define the <b>struct timespec</b> structure as described in <i>&lt;time.h&gt;</i>.</p>
<p>The tag <b>sigevent</b> shall be declared as naming an incomplete structure type, the contents of which are described in the <i>&lt;signal.h&gt;</i> header.</p>
<p>The <i>&lt;mqueue.h&gt;</i> header shall define the <b>mq_attr</b> structure, which is used in getting and setting the attributes of a message queue. Attributes are initially set when the message queue is created. An <b>mq_attr</b> structure shall have at least the following fields:</p>
 <pre>long    mq_flags    Message queue flags.
long    mq_maxmsg   Maximum number of messages.
long    mq_msgsize  Maximum message size.
long    mq_curmsgs  Number of messages currently queued.</pre> <p>The following shall be declared as functions and may also be defined as macros. Function prototypes shall be provided.</p>
 <pre>int      mq_close(mqd_t);
int      mq_getattr(mqd_t, struct mq_attr *);
int      mq_notify(mqd_t, const struct sigevent *);
mqd_t    mq_open(const char *, int, ...);
ssize_t  mq_receive(mqd_t, char *, size_t, unsigned *);
int      mq_send(mqd_t, const char *, size_t, unsigned);
int      mq_setattr(mqd_t, const struct mq_attr *restrict,
             struct mq_attr *restrict);
ssize_t  mq_timedreceive(mqd_t, char *restrict, size_t,
             unsigned *restrict, const struct timespec *restrict);
int      mq_timedsend(mqd_t, const char *, size_t, unsigned,
             const struct timespec *);
int      mq_unlink(const char *);</pre> <p>Inclusion of the <i>&lt;mqueue.h&gt;</i> header may make visible symbols defined in the headers <i>&lt;fcntl.h&gt;</i>, <i>&lt;signal.h&gt;</i>, and <i>&lt;time.h&gt;</i>.</p>
<p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><b>&lt;fcntl.h&gt;</b></i>, <i><b>&lt;signal.h&gt;</b></i>, <i><b>&lt;sys_types.h&gt;</b></i>, <i><b>&lt;time.h&gt;</b></i></p>
<p>The System Interfaces volume of POSIX.1‐2017, <i><i>mq_close</i>()</i>, <i><i>mq_getattr</i>()</i>, <i><i>mq_notify</i>()</i>, <i><i>mq_open</i>()</i>, <i><i>mq_receive</i>()</i>, <i><i>mq_send</i>()</i>, <i><i>mq_setattr</i>()</i>, <i><i>mq_unlink</i>()</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>

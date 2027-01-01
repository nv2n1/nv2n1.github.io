---
title: "mq_getattr(2)"
name: "mq_getattr"
section: "2"
letter: "m"
url: "/docs/linux/man/2-mq_getattr/"
description: "mq_getattr – get message queue attributes (REALTIME)"
---

<p><code>mq_getattr</code> – get message queue attributes (REALTIME)</p> <h2>LIBRARY</h2>
<p>POSIX Real-time Library (librt, -lrt)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;mqueue.h&gt;
int
mq_getattr(mqd_t mqdes, struct mq_attr *mqstat);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>mq_getattr</code>() system call obtains status information and attributes of the message queue and the open message queue description associated with the message queue descriptor.</p>
<p>The <var>mqdes</var> argument specifies a message queue descriptor.</p>
<p>The results are returned in the <var>mq_attr</var> structure referenced by the <var>mqstat</var> argument.</p>
<p>Upon return, the following members will have the values associated with the open message queue description as set when the message queue was opened and as modified by subsequent <code>mq_setattr</code>() calls: <var>mq_flags</var>.</p>
<p>The following attributes of the message queue will be returned as set at message queue creation: <var>mq_maxmsg</var>, <var>mq_msgsize</var>.</p>
<p>Upon return, the following members within the <var>mq_attr</var> structure referenced by the <var>mqstat</var> argument will be set to the current state of the message queue:</p>
<dl> 
<dt><var>mq_curmsgs</var></dt> 
<dd>The number of messages currently on the queue.</dd>
</dl> <h2>RETURN VALUES</h2>
<p>Upon successful completion, the value 0 is returned; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <code>mq_getattr</code>() system call will fail if:</p>
<dl> 
<dt>[<code>EBADF</code>]</dt> 
<dd>The <var>mqdes</var> argument is not a valid message queue descriptor.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-mq_open/">mq_open</a>(2), mq_send(2), mq_setattr(2), <a href="/docs/linux/man/2-mq_timedsend/">mq_timedsend</a>(2)</p> <h2>STANDARDS</h2>
<p>The <code>mq_getattr</code>() system call conforms to IEEE Std 1003.1-2004 (“POSIX.1”).</p> <h2>HISTORY</h2>
<p>Support for POSIX message queues first appeared in FreeBSD 7.0.</p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1, 2004 Edition, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 6, Copyright (C) 2001-2004 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html.</p>

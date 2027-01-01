---
title: "mq_setattr(2)"
name: "mq_setattr"
section: "2"
letter: "m"
url: "/docs/linux/man/2-mq_setattr/"
description: "mq_setattr – set message queue attributes (REALTIME)"
---

<p><code>mq_setattr</code> – set message queue attributes (REALTIME)</p> <h2>LIBRARY</h2>
<p>POSIX Real-time Library (librt, -lrt)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;mqueue.h&gt;
int
mq_setattr(mqd_t mqdes, const struct mq_attr *restrict mqstat, struct mq_attr *restrict omqstat);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>mq_setattr</code>() system call sets attributes associated with the open message queue description referenced by the message queue descriptor specified by <var>mqdes</var>. The message queue attributes corresponding to the following members defined in the <var>mq_attr</var> structure will be set to the specified values upon successful completion of <code>mq_setattr</code>():</p>
<dl> 
<dt><var>mq_flags</var></dt> 
<dd>The value of this member is zero or <code>O_NONBLOCK</code>.</dd>
</dl>
<p>The values of the <var>mq_maxmsg</var>, <var>mq_msgsize</var>, and <var>mq_curmsgs</var> members of the <var>mq_attr</var> structure are ignored by <code>mq_setattr</code>().</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion, the function returns a value of zero and the attributes of the message queue will have been changed as specified.</p>
<p>Otherwise, the message queue attributes are unchanged, and the function returns a value of -1 and sets the global variable <var>errno</var> to indicate the error.</p> <h2>ERRORS</h2>
<p>The <code>mq_setattr</code>() system call will fail if:</p>
<dl> 
<dt>[<code>EBADF</code>]</dt> 
<dd>The <var>mqdes</var> argument is not a valid message queue descriptor.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-mq_open/">mq_open</a>(2), mq_send(2), <a href="/docs/linux/man/2-mq_timedsend/">mq_timedsend</a>(2)</p> <h2>STANDARDS</h2>
<p>The <code>mq_setattr</code>() system call conforms to IEEE Std 1003.1-2004 (“POSIX.1”).</p> <h2>HISTORY</h2>
<p>Support for POSIX message queues first appeared in FreeBSD 7.0.</p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1, 2004 Edition, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 6, Copyright (C) 2001-2004 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html.</p>

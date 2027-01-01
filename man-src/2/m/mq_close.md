---
title: "mq_close(2)"
name: "mq_close"
section: "2"
letter: "m"
url: "/docs/linux/man/2-mq_close/"
description: "mq_close – close a message queue (REALTIME)"
---

<p><code>mq_close</code> – close a message queue (REALTIME)</p> <h2>LIBRARY</h2>
<p>POSIX Real-time Library (librt, -lrt)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;mqueue.h&gt;
int
mq_close(mqd_t mqdes);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>mq_close</code>() system call removes the association between the message queue descriptor, <var>mqdes</var>, and its message queue. The results of using this message queue descriptor after successful return from this <code>mq_close</code>(), and until the return of this message queue descriptor from a subsequent <code>mq_open</code>(), are undefined.</p>
<p>If the process has successfully attached a notification request to the message queue via this <var>mqdes</var>, this attachment will be removed, and the message queue is available for another process to attach for notification.</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion, the value 0 is returned; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <code>mq_close</code>() system call will fail if:</p>
<dl> 
<dt>[<code>EBADF</code>]</dt> 
<dd>The <var>mqdes</var> argument is not a valid message queue descriptor.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-mq_open/">mq_open</a>(2), <a href="/docs/linux/man/2-mq_unlink/">mq_unlink</a>(2)</p> <h2>STANDARDS</h2>
<p>The <code>mq_close</code>() system call conforms to IEEE Std 1003.1-2004 (“POSIX.1”).</p> <h2>HISTORY</h2>
<p>Support for POSIX message queues first appeared in FreeBSD 7.0.</p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1, 2004 Edition, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 6, Copyright (C) 2001-2004 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html.</p>

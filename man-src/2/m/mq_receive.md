---
title: "mq_receive(2)"
name: "mq_receive"
section: "2"
letter: "m"
url: "/docs/linux/man/2-mq_receive/"
description: "mq_receive, mq_timedreceive – receive a message from message queue (REALTIME)"
---

<p><code>mq_receive</code>, <code>mq_timedreceive</code> – receive a message from message queue (REALTIME)</p> <h2>LIBRARY</h2>
<p>POSIX Real-time Library (librt, -lrt)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;mqueue.h&gt;
ssize_t
mq_receive(mqd_t mqdes, char *msg_ptr, size_t msg_len, unsigned *msg_prio);
ssize_t
mq_timedreceive(mqd_t mqdes, char *msg_ptr, size_t msg_len, unsigned *msg_prio, const struct timespec *abs_timeout);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>mq_receive</code>() system call receives oldest of the highest priority message(s) from the message queue specified by <var>mqdes</var>. If the size of the buffer in bytes, specified by the <var>msg_len</var> argument, is less than the <var>mq_msgsize</var> attribute of the message queue, the system call will fail and return an error. Otherwise, the selected message will be removed from the queue and copied to the buffer pointed to by the <var>msg_ptr</var> argument.</p>
<p>If the argument <var>msg_prio</var> is not <code>NULL</code>, the priority of the selected message will be stored in the location referenced by <var>msg_prio</var>. If the specified message queue is empty and <code>O_NONBLOCK</code> is not set in the message queue description associated with <var>mqdes</var>, <code>mq_receive</code>() will block until a message is enqueued on the message queue or until <code>mq_receive</code>() is interrupted by a signal. If more than one thread is waiting to receive a message when a message arrives at an empty queue and the Priority Scheduling option is supported, then the thread of highest priority that has been waiting the longest will be selected to receive the message. Otherwise, it is unspecified which waiting thread receives the message. If the specified message queue is empty and <code>O_NONBLOCK</code> is set in the message queue description associated with <var>mqdes</var>, no message will be removed from the queue, and <code>mq_receive</code>() will return an error.</p>
<p>The <code>mq_timedreceive</code>() system call will receive the oldest of the highest priority messages from the message queue specified by <var>mqdes</var> as described for the <code>mq_receive</code>() system call. However, if <code>O_NONBLOCK</code> was not specified when the message queue was opened via the <code>mq_open</code>() system call, and no message exists on the queue to satisfy the receive, the wait for such a message will be terminated when the specified timeout expires. If <code>O_NONBLOCK</code> is set, this system call is equivalent to <code>mq_receive</code>().</p>
<p>The timeout expires when the absolute time specified by <var>abs_timeout</var> passes, as measured by the clock on which timeouts are based (that is, when the value of that clock equals or exceeds <var>abs_timeout</var>), or if the absolute time specified by <var>abs_timeout</var> has already been passed at the time of the call.</p>
<p>The timeout is based on the <code>CLOCK_REALTIME</code> clock.</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion, the <code>mq_receive</code>() and <code>mq_timedreceive</code>() system calls return the length of the selected message in bytes and the message is removed from the queue. Otherwise, no message is removed from the queue, the system call returns a value of -1, and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <code>mq_receive</code>() and <code>mq_timedreceive</code>() system calls will fail if:</p>
<dl> 
<dt>[<code>EAGAIN</code>]</dt> 
<dd><code>O_NONBLOCK</code> flag is set in the message queue description associated with <var>mqdes</var>, and the specified message queue is empty.</dd> 
<dt>[<code>EBADF</code>]</dt> 
<dd>The <var>mqdes</var> argument is not a valid message queue descriptor open for reading.</dd> 
<dt>[<code>EMSGSIZE</code>]</dt> 
<dd>The specified message buffer size, <var>msg_len</var>, is less than the message size attribute of the message queue.</dd> 
<dt>[<code>EINTR</code>]</dt> 
<dd>The <code>mq_receive</code>() or <code>mq_timedreceive</code>() operation was interrupted by a signal.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The process or thread would have blocked, and the <var>abs_timeout</var> parameter specified a nanoseconds field value less than zero or greater than or equal to 1000 million.</dd> 
<dt>[<code>ETIMEDOUT</code>]</dt> 
<dd>The <code>O_NONBLOCK</code> flag was not set when the message queue was opened, but no message arrived on the queue before the specified timeout expired.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-mq_open/">mq_open</a>(2), mq_send(2), <a href="/docs/linux/man/2-mq_timedsend/">mq_timedsend</a>(2)</p> <h2>STANDARDS</h2>
<p>The <code>mq_receive</code>() and <code>mq_timedreceive</code>() system calls conform to IEEE Std 1003.1-2004 (“POSIX.1”).</p> <h2>HISTORY</h2>
<p>Support for POSIX message queues first appeared in FreeBSD 7.0.</p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1, 2004 Edition, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 6, Copyright (C) 2001-2004 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html.</p>

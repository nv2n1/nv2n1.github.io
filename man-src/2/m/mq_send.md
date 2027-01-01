---
title: "mq_send(2)"
name: "mq_send"
section: "2"
letter: "m"
url: "/docs/linux/man/2-mq_send/"
description: "mq_send, mq_timedsend – send a message to message queue (REALTIME)"
---

<p><code>mq_send</code>, <code>mq_timedsend</code> – send a message to message queue (REALTIME)</p> <h2>LIBRARY</h2>
<p>POSIX Real-time Library (librt, -lrt)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;mqueue.h&gt;
int
mq_send(mqd_t mqdes, const char *msg_ptr, size_t msg_len, unsigned msg_prio);
int
mq_timedsend(mqd_t mqdes, const char *msg_ptr, size_t msg_len, unsigned msg_prio, const struct timespec *abs_timeout);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>mq_send</code>() system call adds the message pointed to by the argument <var>msg_ptr</var> to the message queue specified by <var>mqdes</var>. The <var>msg_len</var> argument specifies the length of the message, in bytes, pointed to by <var>msg_ptr</var>. The value of <var>msg_len</var> should be less than or equal to the <var>mq_msgsize</var> attribute of the message queue, or <code>mq_send</code>() will fail.</p>
<p>If the specified message queue is not full, <code>mq_send</code>() will behave as if the message is inserted into the message queue at the position indicated by the <var>msg_prio</var> argument. A message with a larger numeric value of <var>msg_prio</var> will be inserted before messages with lower values of <var>msg_prio</var>. A message will be inserted after other messages in the queue, if any, with equal <var>msg_prio</var>. The value of <var>msg_prio</var> should be less than {<code>MQ_PRIO_MAX</code>}.</p>
<p>If the specified message queue is full and <code>O_NONBLOCK</code> is not set in the message queue description associated with <var>mqdes</var>, <code>mq_send</code>() will block until space becomes available to enqueue the message, or until <code>mq_send</code>() is interrupted by a signal. If more than one thread is waiting to send when space becomes available in the message queue and the Priority Scheduling option is supported, then the thread of the highest priority that has been waiting the longest will be unblocked to send its message. Otherwise, it is unspecified which waiting thread is unblocked. If the specified message queue is full and <code>O_NONBLOCK</code> is set in the message queue description associated with <var>mqdes</var>, the message will not be queued and <code>mq_send</code>() will return an error.</p>
<p>The <code>mq_timedsend</code>() system call will add a message to the message queue specified by <var>mqdes</var> in the manner defined for the <code>mq_send</code>() system call. However, if the specified message queue is full and <code>O_NONBLOCK</code> is not set in the message queue description associated with <var>mqdes</var>, the wait for sufficient room in the queue will be terminated when the specified timeout expires. If <code>O_NONBLOCK</code> is set in the message queue description, this system call is equivalent to <code>mq_send</code>().</p>
<p>The timeout will expire when the absolute time specified by <var>abs_timeout</var> passes, as measured by the clock on which timeouts are based (that is, when the value of that clock equals or exceeds <var>abs_timeout</var>), or if the absolute time specified by <var>abs_timeout</var> has already been passed at the time of the call.</p>
<p>The timeout is based on the <code>CLOCK_REALTIME</code> clock.</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion, the <code>mq_send</code>() and <code>mq_timedsend</code>() system calls return a value of zero. Otherwise, no message will be enqueued, the system calls return -1, and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <code>mq_send</code>() and <code>mq_timedsend</code>() system calls will fail if:</p>
<dl> 
<dt>[<code>EAGAIN</code>]</dt> 
<dd>The <code>O_NONBLOCK</code> flag is set in the message queue description associated with <var>mqdes</var>, and the specified message queue is full.</dd> 
<dt>[<code>EBADF</code>]</dt> 
<dd>The <var>mqdes</var> argument is not a valid message queue descriptor open for writing.</dd> 
<dt>[<code>EINTR</code>]</dt> 
<dd>A signal interrupted the call to <code>mq_send</code>() or <code>mq_timedsend</code>().</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The value of <var>msg_prio</var> was outside the valid range.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The process or thread would have blocked, and the <var>abs_timeout</var> parameter specified a nanoseconds field value less than zero or greater than or equal to 1000 million.</dd> 
<dt>[<code>EMSGSIZE</code>]</dt> 
<dd>The specified message length, <var>msg_len</var>, exceeds the message size attribute of the message queue.</dd> 
<dt>[<code>ETIMEDOUT</code>]</dt> 
<dd>The <code>O_NONBLOCK</code> flag was not set when the message queue was opened, but the timeout expired before the message could be added to the queue.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-mq_open/">mq_open</a>(2), mq_receive(2), mq_setattr(2), <a href="/docs/linux/man/2-mq_timedreceive/">mq_timedreceive</a>(2)</p> <h2>STANDARDS</h2>
<p>The <code>mq_send</code>() and <code>mq_timedsend</code>() system calls conform to IEEE Std 1003.1-2004 (“POSIX.1”).</p> <h2>HISTORY</h2>
<p>Support for POSIX message queues first appeared in FreeBSD 7.0.</p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1, 2004 Edition, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 6, Copyright (C) 2001-2004 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html.</p>

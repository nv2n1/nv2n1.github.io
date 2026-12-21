---

title: "mq_timedreceive(2)"
name: "mq_timedreceive"
section: "2"
letter: "m"
url: "/docs/linux/man/2-mq_timedreceive/"
description: "mq_receive, mq_timedreceive – receive a message from a message queue"
---

<p>mq_receive, mq_timedreceive – receive a message from a message queue</p> <h2>LIBRARY</h2>
<p>Real-time library (<i>librt</i>, <i>-lrt</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;mqueue.h&gt;
ssize_t mq_receive(size_t msg_len;
                   mqd_t mqdes, char msg_ptr[msg_len],
                   size_t msg_len, unsigned int *msg_prio);
#include &lt;time.h&gt;
#include &lt;mqueue.h&gt;
ssize_t mq_timedreceive(size_t msg_len;
                   mqd_t mqdes, char *restrict msg_ptr[msg_len],
                   size_t msg_len, unsigned int *restrict msg_prio,
                   const struct timespec *restrict abs_timeout);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>mq_timedreceive():</p><pre><code>    _POSIX_C_SOURCE &gt;= 200112L</code></pre><h2>DESCRIPTION</h2>
<p><b>mq_receive</b>() removes the oldest message with the highest priority from the message queue referred to by the message queue descriptor <i>mqdes</i>, and places it in the buffer pointed to by <i>msg_ptr</i>. The <i>msg_len</i> argument specifies the size of the buffer pointed to by <i>msg_ptr</i>; this must be greater than or equal to the <i>mq_msgsize</i> attribute of the queue (see <b><a href="/docs/linux/man/3-mq_getattr/">mq_getattr</a></b>(3)). If <i>msg_prio</i> is not NULL, then the buffer to which it points is used to return the priority associated with the received message.</p>
<p>If the queue is empty, then, by default, <b>mq_receive</b>() blocks until a message becomes available, or the call is interrupted by a signal handler. If the <b>O_NONBLOCK</b> flag is enabled for the message queue description, then the call instead fails immediately with the error <b>EAGAIN</b>.</p>
<p><b>mq_timedreceive</b>() behaves just like <b>mq_receive</b>(), except that if the queue is empty and the <b>O_NONBLOCK</b> flag is not enabled for the message queue description, then <i>abs_timeout</i> points to a structure which specifies how long the call will block. This value is an absolute timeout in seconds and nanoseconds since the Epoch, 1970-01-01 00:00:00 +0000 (UTC), specified in a <b><a href="/docs/linux/man/3-timespec/">timespec</a></b>(3) structure.</p>
<p>If no message is available, and the timeout has already expired by the time of the call, <b>mq_timedreceive</b>() returns immediately.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>mq_receive</b>() and <b>mq_timedreceive</b>() return the number of bytes in the received message; on error, -1 is returned, with <i>errno</i> set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EAGAIN</b></dt> 
<dd>The queue was empty, and the <b>O_NONBLOCK</b> flag was set for the message queue description referred to by <i>mqdes</i>.</dd> 
<dt><b>EBADF</b></dt> 
<dd>The descriptor specified in <i>mqdes</i> was invalid or not opened for reading.</dd> 
<dt><b>EINTR</b></dt> 
<dd>The call was interrupted by a signal handler; see <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7).</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The call would have blocked, and <i>abs_timeout</i> was invalid, either because <i>tv_sec</i> was less than zero, or because <i>tv_nsec</i> was less than zero or greater than 1000 million.</dd> 
<dt><b>EMSGSIZE</b></dt> 
<dd><i>msg_len</i> was less than the <i>mq_msgsize</i> attribute of the message queue.</dd> 
<dt><b>ETIMEDOUT</b></dt> 
<dd>The call timed out before a message could be transferred.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>mq_receive (), mq_timedreceive ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>VERSIONS</h2>
<p>On Linux, <b>mq_timedreceive</b>() is a system call, and <b>mq_receive</b>() is a library function layered on top of that system call.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-mq_close/">mq_close</a></b>(3), <b><a href="/docs/linux/man/3-mq_getattr/">mq_getattr</a></b>(3), <b><a href="/docs/linux/man/3-mq_notify/">mq_notify</a></b>(3), <b><a href="/docs/linux/man/3-mq_open/">mq_open</a></b>(3), <b><a href="/docs/linux/man/3-mq_send/">mq_send</a></b>(3), <b><a href="/docs/linux/man/3-mq_unlink/">mq_unlink</a></b>(3), <b><a href="/docs/linux/man/3-timespec/">timespec</a></b>(3), <b><a href="/docs/linux/man/7-mq_overview/">mq_overview</a></b>(7), <b><a href="/docs/linux/man/7-time/">time</a></b>(7)</p>

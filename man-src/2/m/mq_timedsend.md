---

title: "mq_timedsend(2)"
name: "mq_timedsend"
section: "2"
letter: "m"
url: "/docs/linux/man/2-mq_timedsend/"
description: "mq_send, mq_timedsend – send a message to a message queue"
---

<p>mq_send, mq_timedsend – send a message to a message queue</p> <h2>LIBRARY</h2>
<p>Real-time library (<i>librt</i>, <i>-lrt</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;mqueue.h&gt;
int mq_send(size_t msg_len;
              mqd_t mqdes, const char msg_ptr[msg_len],
              size_t msg_len, unsigned int msg_prio);
#include &lt;time.h&gt;
#include &lt;mqueue.h&gt;
int mq_timedsend(size_t msg_len;
              mqd_t mqdes, const char msg_ptr[msg_len],
              size_t msg_len, unsigned int msg_prio,
              const struct timespec *abs_timeout);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>mq_timedsend():</p><pre><code>    _POSIX_C_SOURCE &gt;= 200112L</code></pre><h2>DESCRIPTION</h2>
<p><b>mq_send</b>() adds the message pointed to by <i>msg_ptr</i> to the message queue referred to by the message queue descriptor <i>mqdes</i>. The <i>msg_len</i> argument specifies the length of the message pointed to by <i>msg_ptr</i>; this length must be less than or equal to the queue's <i>mq_msgsize</i> attribute. Zero-length messages are allowed.</p>
<p>The <i>msg_prio</i> argument is a nonnegative integer that specifies the priority of this message. Messages are placed on the queue in decreasing order of priority, with newer messages of the same priority being placed after older messages with the same priority. See <b><a href="/docs/linux/man/7-mq_overview/">mq_overview</a></b>(7) for details on the range for the message priority.</p>
<p>If the message queue is already full (i.e., the number of messages on the queue equals the queue's <i>mq_maxmsg</i> attribute), then, by default, <b>mq_send</b>() blocks until sufficient space becomes available to allow the message to be queued, or until the call is interrupted by a signal handler. If the <b>O_NONBLOCK</b> flag is enabled for the message queue description, then the call instead fails immediately with the error <b>EAGAIN</b>.</p>
<p><b>mq_timedsend</b>() behaves just like <b>mq_send</b>(), except that if the queue is full and the <b>O_NONBLOCK</b> flag is not enabled for the message queue description, then <i>abs_timeout</i> points to a structure which specifies how long the call will block. This value is an absolute timeout in seconds and nanoseconds since the Epoch, 1970-01-01 00:00:00 +0000 (UTC), specified in a <b><a href="/docs/linux/man/3-timespec/">timespec</a></b>(3) structure.</p>
<p>If the message queue is full, and the timeout has already expired by the time of the call, <b>mq_timedsend</b>() returns immediately.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>mq_send</b>() and <b>mq_timedsend</b>() return zero; on error, -1 is returned, with <i>errno</i> set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EAGAIN</b></dt> 
<dd>The queue was full, and the <b>O_NONBLOCK</b> flag was set for the message queue description referred to by <i>mqdes</i>.</dd> 
<dt><b>EBADF</b></dt> 
<dd>The descriptor specified in <i>mqdes</i> was invalid or not opened for writing.</dd> 
<dt><b>EINTR</b></dt> 
<dd>The call was interrupted by a signal handler; see <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7).</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The call would have blocked, and <i>abs_timeout</i> was invalid, either because <i>tv_sec</i> was less than zero, or because <i>tv_nsec</i> was less than zero or greater than 1000 million.</dd> 
<dt><b>EMSGSIZE</b></dt> 
<dd><i>msg_len</i> was greater than the <i>mq_msgsize</i> attribute of the message queue.</dd> 
<dt><b>ETIMEDOUT</b></dt> 
<dd>The call timed out before a message could be transferred.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>mq_send (), mq_timedsend ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>VERSIONS</h2>
<p>On Linux, <b>mq_timedsend</b>() is a system call, and <b>mq_send</b>() is a library function layered on top of that system call.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-mq_close/">mq_close</a></b>(3), <b><a href="/docs/linux/man/3-mq_getattr/">mq_getattr</a></b>(3), <b><a href="/docs/linux/man/3-mq_notify/">mq_notify</a></b>(3), <b><a href="/docs/linux/man/3-mq_open/">mq_open</a></b>(3), <b><a href="/docs/linux/man/3-mq_receive/">mq_receive</a></b>(3), <b><a href="/docs/linux/man/3-mq_unlink/">mq_unlink</a></b>(3), <b><a href="/docs/linux/man/3-timespec/">timespec</a></b>(3), <b><a href="/docs/linux/man/7-mq_overview/">mq_overview</a></b>(7), <b><a href="/docs/linux/man/7-time/">time</a></b>(7)</p>

---
title: "zmq_recv(3)"
name: "zmq_recv"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zmq_recv/"
description: "zmq_recv – receive a message part from a socket"
---

<p>zmq_recv – receive a message part from a socket</p> <h2>SYNOPSIS</h2>
<pre><code>int zmq_recv (void *socket, void
    *buf, size_t len, int
    flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>zmq_recv()</i> function shall receive a message from the socket referenced by the <i>socket</i> argument and store it in the buffer referenced by the <i>buf</i> argument. Any bytes exceeding the length specified by the <i>len</i> argument shall be truncated. If there are no messages available on the specified <i>socket</i> the <i>zmq_recv()</i> function shall block until the request can be satisfied. The <i>flags</i> argument is a combination of the flags defined below: The <i>buf</i> argument may be null if len is zero.</p>
<p><b>ZMQ_DONTWAIT</b></p>
<p>Specifies that the operation should be performed in non-blocking mode. If there are no messages available on the specified <i>socket</i>, the <i>zmq_recv()</i> function shall fail with <i>errno</i> set to EAGAIN.</p> <h3>Multi-part messages</h3>
<p>A 0MQ message is composed of 1 or more message parts. 0MQ ensures atomic delivery of messages: peers shall receive either all <i>message parts</i> of a message or none at all. The total number of message parts is unlimited except by available memory.</p>
<p>An application that processes multi-part messages must use the <i>ZMQ_RCVMORE</i> <b><a href="/docs/linux/man/3-zmq_getsockopt/">zmq_getsockopt</a></b>(3) option after calling <i>zmq_recv()</i> to determine if there are further parts to receive.</p> <h2>RETURN VALUE</h2>
<p>The <i>zmq_recv()</i> function shall return number of bytes in the message if successful. Note that the value can exceed the value of the <i>len</i> parameter in case the message was truncated. If not successful the function shall return -1 and set <i>errno</i> to one of the values defined below.</p> <h2>ERRORS</h2>
<p><b>EAGAIN</b></p>
<p>Either the timeout set via the socket-option ZMQ_RCVTIMEO (see <b><a href="/docs/linux/man/3-zmq_setsockopt/">zmq_setsockopt</a></b>(3)) has been reached (flag ZMQ_DONTWAIT not set) without being able to read a message from the socket or there are no messages available at the moment (flag ZMQ_DONTWAIT set) and the operation would block.</p>
<p><b>ENOTSUP</b></p>
<p>The <i>zmq_recv()</i> operation is not supported by this socket type.</p>
<p><b>EFSM</b></p>
<p>The <i>zmq_recv()</i> operation cannot be performed on this socket at the moment due to the socket not being in the appropriate state. This error may occur with socket types that switch between several states, such as ZMQ_REP. See the <i>messaging patterns</i> section of <b><a href="/docs/linux/man/3-zmq_socket/">zmq_socket</a></b>(3) for more information.</p>
<p><b>ETERM</b></p>
<p>The 0MQ <i>context</i> associated with the specified <i>socket</i> was terminated.</p>
<p><b>ENOTSOCK</b></p>
<p>The provided <i>socket</i> was invalid.</p>
<p><b>EINTR</b></p>
<p>The operation was interrupted by delivery of a signal before a message was available.</p> <h2>EXAMPLE</h2>
<p><b>Receiving a message from a socket</b>.</p>
 <pre>char buf [256];
nbytes = zmq_recv (socket, buf, 256, 0);
assert (nbytes != -1);</pre>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-zmq_send/">zmq_send</a></b>(3) <b><a href="/docs/linux/man/3-zmq_getsockopt/">zmq_getsockopt</a></b>(3) <b><a href="/docs/linux/man/3-zmq_setsockopt/">zmq_setsockopt</a></b>(3) <b>zmq_socket</b>(7) <b><a href="/docs/linux/man/7-zmq/">zmq</a></b>(7)</p> <h2>AUTHORS</h2>
<p>This page was written by the 0MQ community. To make a change please read the 0MQ Contribution Policy at <b>http://www.zeromq.org/docs:contributing</b>.</p>

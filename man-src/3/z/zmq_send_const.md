---
title: "zmq_send_const(3)"
name: "zmq_send_const"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zmq_send_const/"
description: "zmq_send_const – send a constant-memory message part on a socket"
---

<p>zmq_send_const – send a constant-memory message part on a socket</p> <h2>SYNOPSIS</h2>
<pre><code>int zmq_send_const (void *socket, const
    void *buf, size_t len, int
    flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>zmq_send_const()</i> function shall queue a message created from the buffer referenced by the <i>buf</i> and <i>len</i> arguments. The message buffer is assumed to be constant-memory and will therefore not be copied or deallocated in any way. The <i>flags</i> argument is a combination of the flags defined below:</p>
<p><b>ZMQ_DONTWAIT</b></p>
<p>For socket types (DEALER, PUSH) that block (either with ZMQ_IMMEDIATE option set and no peer available, or all peers having full high-water mark), specifies that the operation should be performed in non-blocking mode. If the message cannot be queued on the <i>socket</i>, the <i>zmq_send_const()</i> function shall fail with <i>errno</i> set to EAGAIN.</p>
<p><b>ZMQ_SNDMORE</b></p>
<p>Specifies that the message being sent is a multi-part message, and that further message parts are to follow. Refer to the section regarding multi-part messages below for a detailed description.</p>

<p><br/>
<b>Note</b></p><p>A successful invocation of <i>zmq_send_const()</i> does not indicate that the message has been transmitted to the network, only that it has been queued on the <i>socket</i> and 0MQ has assumed responsibility for the message.</p>
 <h3>Multi-part messages</h3>
<p>A 0MQ message is composed of 1 or more message parts. 0MQ ensures atomic delivery of messages: peers shall receive either all <i>message parts</i> of a message or none at all. The total number of message parts is unlimited except by available memory.</p>
<p>An application that sends multi-part messages must use the <i>ZMQ_SNDMORE</i> flag when sending each message part except the final one.</p> <h2>RETURN VALUE</h2>
<p>The <i>zmq_send_const()</i> function shall return number of bytes in the message if successful. Otherwise it shall return -1 and set <i>errno</i> to one of the values defined below.</p> <h2>ERRORS</h2>
<p><b>EAGAIN</b></p>
<p>Non-blocking mode was requested and the message cannot be sent at the moment.</p>
<p><b>ENOTSUP</b></p>
<p>The <i>zmq_send_const()</i> operation is not supported by this socket type.</p>
<p><b>EFSM</b></p>
<p>The <i>zmq_send_const()</i> operation cannot be performed on this socket at the moment due to the socket not being in the appropriate state. This error may occur with socket types that switch between several states, such as ZMQ_REP. See the <i>messaging patterns</i> section of <b><a href="/docs/linux/man/3-zmq_socket/">zmq_socket</a></b>(3) for more information.</p>
<p><b>ETERM</b></p>
<p>The 0MQ <i>context</i> associated with the specified <i>socket</i> was terminated.</p>
<p><b>ENOTSOCK</b></p>
<p>The provided <i>socket</i> was invalid.</p>
<p><b>EINTR</b></p>
<p>The operation was interrupted by delivery of a signal before the message was sent.</p>
<p><b>EHOSTUNREACH</b></p>
<p>The message cannot be routed.</p> <h2>EXAMPLE</h2>
<p><b>Sending a multi-part message</b>.</p>
 <pre>/* Send a multi-part message consisting of three parts to socket */
rc = zmq_send_const (socket, &quot;ABC&quot;, 3, ZMQ_SNDMORE);
assert (rc == 3);
rc = zmq_send_const (socket, &quot;DEFGH&quot;, 5, ZMQ_SNDMORE);
assert (rc == 5);
/* Final part; no more parts to follow */
rc = zmq_send_const (socket, &quot;JK&quot;, 2, 0);
assert (rc == 2);</pre>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-zmq_send/">zmq_send</a></b>(3) <b><a href="/docs/linux/man/3-zmq_recv/">zmq_recv</a></b>(3) <b>zmq_socket</b>(7) <b><a href="/docs/linux/man/7-zmq/">zmq</a></b>(7)</p> <h2>AUTHORS</h2>
<p>This page was written by the 0MQ community. To make a change please read the 0MQ Contribution Policy at <b>http://www.zeromq.org/docs:contributing</b>.</p>

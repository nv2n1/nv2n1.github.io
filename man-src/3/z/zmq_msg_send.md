---
title: "zmq_msg_send(3)"
name: "zmq_msg_send"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zmq_msg_send/"
description: "zmq_msg_send – send a message part on a socket"
---

<p>zmq_msg_send – send a message part on a socket</p> <h2>SYNOPSIS</h2>
<pre><code>int zmq_msg_send (zmq_msg_t *msg, void
    *socket, int flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>zmq_msg_send()</i> function is identical to <b><a href="/docs/linux/man/3-zmq_sendmsg/">zmq_sendmsg</a></b>(3), which shall be deprecated in future versions. <i>zmq_msg_send()</i> is more consistent with other message manipulation functions.</p>
<p>The <i>zmq_msg_send()</i> function shall queue the message referenced by the <i>msg</i> argument to be sent to the socket referenced by the <i>socket</i> argument. The <i>flags</i> argument is a combination of the flags defined below:</p>
<p><b>ZMQ_DONTWAIT</b></p>
<p>For socket types (DEALER, PUSH) that block (either with ZMQ_IMMEDIATE option set and no peer available, or all peers having full high-water mark), specifies that the operation should be performed in non-blocking mode. If the message cannot be queued on the <i>socket</i>, the <i>zmq_msg_send()</i> function shall fail with <i>errno</i> set to EAGAIN.</p>
<p><b>ZMQ_SNDMORE</b></p>
<p>Specifies that the message being sent is a multi-part message, and that further message parts are to follow. Refer to the section regarding multi-part messages below for a detailed description.</p>
<p>The <i>zmq_msg_t</i> structure passed to <i>zmq_msg_send()</i> is nullified on a successful call. If you want to send the same message to multiple sockets you have to copy it (e.g. using <i>zmq_msg_copy()</i>). If the call fails, the <i>zmq_msg_t</i> structure stays intact, and must be consumed by another call to <i>zmq_msg_send()</i> on the same or another socket, or released using <i>zmq_msg_close()</i> to avoid a memory leak.</p>

<p><br/>
<b>Note</b></p><p>A successful invocation of <i>zmq_msg_send()</i> does not indicate that the message has been transmitted to the network, only that it has been queued on the <i>socket</i> and 0MQ has assumed responsibility for the message. You do not need to call <i>zmq_msg_close()</i> after a successful <i>zmq_msg_send()</i>.</p>
 <h3>Multi-part messages</h3>
<p>A 0MQ message is composed of 1 or more message parts. Each message part is an independent <i>zmq_msg_t</i> in its own right. 0MQ ensures atomic delivery of messages: peers shall receive either all <i>message parts</i> of a message or none at all. The total number of message parts is unlimited except by available memory.</p>
<p>An application that sends multi-part messages must use the <i>ZMQ_SNDMORE</i> flag when sending each message part except the final one.</p> <h2>RETURN VALUE</h2>
<p>The <i>zmq_msg_send()</i> function shall return number of bytes in the message if successful (if number of bytes is higher than <i>MAX_INT</i>, the function will return <i>MAX_INT</i>). Otherwise it shall return -1 and set <i>errno</i> to one of the values defined below.</p> <h2>ERRORS</h2>
<p><b>EAGAIN</b></p>
<p>Non-blocking mode was requested and the message cannot be sent at the moment.</p>
<p><b>ENOTSUP</b></p>
<p>The <i>zmq_msg_send()</i> operation is not supported by this socket type.</p>
<p><b>EINVAL</b></p>
<p>The sender tried to send multipart data, which the socket type does not allow.</p>
<p><b>EFSM</b></p>
<p>The <i>zmq_msg_send()</i> operation cannot be performed on this socket at the moment due to the socket not being in the appropriate state. This error may occur with socket types that switch between several states, such as ZMQ_REP. See the <i>messaging patterns</i> section of <b><a href="/docs/linux/man/3-zmq_socket/">zmq_socket</a></b>(3) for more information.</p>
<p><b>ETERM</b></p>
<p>The 0MQ <i>context</i> associated with the specified <i>socket</i> was terminated.</p>
<p><b>ENOTSOCK</b></p>
<p>The provided <i>socket</i> was invalid.</p>
<p><b>EINTR</b></p>
<p>The operation was interrupted by delivery of a signal before the message was sent.</p>
<p><b>EFAULT</b></p>
<p>Invalid message.</p>
<p><b>EHOSTUNREACH</b></p>
<p>The message cannot be routed.</p> <h2>EXAMPLE</h2>
<p><b>Filling in a message and sending it to a socket</b>.</p>
 <pre>/* Create a new message, allocating 6 bytes for message content */
zmq_msg_t msg;
int rc = zmq_msg_init_size (&amp;msg, 6);
assert (rc == 0);
/* Fill in message content with 'AAAAAA' */
memset (zmq_msg_data (&amp;msg), 'A', 6);
/* Send the message to the socket */
rc = zmq_msg_send (&amp;msg, socket, 0);
assert (rc == 6);</pre> <p><b>Sending a multi-part message</b>.</p>
 <pre>/* Send a multi-part message consisting of three parts to socket */
rc = zmq_msg_send (&amp;part1, socket, ZMQ_SNDMORE);
rc = zmq_msg_send (&amp;part2, socket, ZMQ_SNDMORE);
/* Final part; no more parts to follow */
rc = zmq_msg_send (&amp;part3, socket, 0);</pre>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-zmq_recv/">zmq_recv</a></b>(3) <b><a href="/docs/linux/man/3-zmq_send/">zmq_send</a></b>(3) <b><a href="/docs/linux/man/3-zmq_msg_recv/">zmq_msg_recv</a></b>(3) <b>zmq_socket</b>(7) <b><a href="/docs/linux/man/7-zmq/">zmq</a></b>(7)</p> <h2>AUTHORS</h2>
<p>This page was written by the 0MQ community. To make a change please read the 0MQ Contribution Policy at <b>http://www.zeromq.org/docs:contributing</b>.</p>

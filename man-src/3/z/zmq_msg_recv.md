---
title: "zmq_msg_recv(3)"
name: "zmq_msg_recv"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zmq_msg_recv/"
description: "zmq_msg_recv – receive a message part from a socket"
---

<p>zmq_msg_recv – receive a message part from a socket</p> <h2>SYNOPSIS</h2>
<pre><code>int zmq_msg_recv (zmq_msg_t *msg, void
    *socket, int flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>zmq_msg_recv()</i> function is identical to <b><a href="/docs/linux/man/3-zmq_recvmsg/">zmq_recvmsg</a></b>(3), which shall be deprecated in future versions. <i>zmq_msg_recv()</i> is more consistent with other message manipulation functions.</p>
<p>The <i>zmq_msg_recv()</i> function shall receive a message part from the socket referenced by the <i>socket</i> argument and store it in the message referenced by the <i>msg</i> argument. Any content previously stored in <i>msg</i> shall be properly deallocated. If there are no message parts available on the specified <i>socket</i> the <i>zmq_msg_recv()</i> function shall block until the request can be satisfied. The <i>flags</i> argument is a combination of the flags defined below:</p>
<p><b>ZMQ_DONTWAIT</b></p>
<p>Specifies that the operation should be performed in non-blocking mode. If there are no messages available on the specified <i>socket</i>, the <i>zmq_msg_recv()</i> function shall fail with <i>errno</i> set to EAGAIN.</p> <h3>Multi-part messages</h3>
<p>A 0MQ message is composed of 1 or more message parts. Each message part is an independent <i>zmq_msg_t</i> in its own right. 0MQ ensures atomic delivery of messages: peers shall receive either all <i>message parts</i> of a message or none at all. The total number of message parts is unlimited except by available memory.</p>
<p>An application that processes multi-part messages must use the <i>ZMQ_RCVMORE</i> <b><a href="/docs/linux/man/3-zmq_getsockopt/">zmq_getsockopt</a></b>(3) option after calling <i>zmq_msg_recv()</i> to determine if there are further parts to receive.</p> <h2>RETURN VALUE</h2>
<p>The <i>zmq_msg_recv()</i> function shall return number of bytes in the message if successful. Otherwise it shall return -1 and set <i>errno</i> to one of the values defined below.</p> <h2>ERRORS</h2>
<p><b>EAGAIN</b></p>
<p>Either the timeout set via the socket-option ZMQ_RCVTIMEO (see <b><a href="/docs/linux/man/3-zmq_setsockopt/">zmq_setsockopt</a></b>(3)) has been reached (flag ZMQ_DONTWAIT not set) without being able to read a message from the socket or there are no messages available at the moment (flag ZMQ_DONTWAIT set) and the operation would block.</p>
<p><b>ENOTSUP</b></p>
<p>The <i>zmq_msg_recv()</i> operation is not supported by this socket type.</p>
<p><b>EFSM</b></p>
<p>The <i>zmq_msg_recv()</i> operation cannot be performed on this socket at the moment due to the socket not being in the appropriate state. This error may occur with socket types that switch between several states, such as ZMQ_REP. See the <i>messaging patterns</i> section of <b><a href="/docs/linux/man/3-zmq_socket/">zmq_socket</a></b>(3) for more information.</p>
<p><b>ETERM</b></p>
<p>The 0MQ <i>context</i> associated with the specified <i>socket</i> was terminated.</p>
<p><b>ENOTSOCK</b></p>
<p>The provided <i>socket</i> was invalid.</p>
<p><b>EINTR</b></p>
<p>The operation was interrupted by delivery of a signal before a message was available.</p>
<p><b>EFAULT</b></p>
<p>The message passed to the function was invalid.</p> <h2>EXAMPLE</h2>
<p><b>Receiving a message from a socket</b>.</p>
 <pre>/* Create an empty 0MQ message */
zmq_msg_t msg;
int rc = zmq_msg_init (&amp;msg);
assert (rc == 0);
/* Block until a message is available to be received from socket */
rc = zmq_msg_recv (&amp;msg, socket, 0);
assert (rc != -1);
/* Release message */
zmq_msg_close (&amp;msg);</pre> <p><b>Receiving a multi-part message</b>.</p>
 <pre>int more;
size_t more_size = sizeof (more);
do {
    /* Create an empty 0MQ message to hold the message part */
    zmq_msg_t part;
    int rc = zmq_msg_init (&amp;part);
    assert (rc == 0);
    /* Block until a message is available to be received from socket */
    rc = zmq_msg_recv (&amp;part, socket, 0);
    assert (rc != -1);
    /* Determine if more message parts are to follow */
    rc = zmq_getsockopt (socket, ZMQ_RCVMORE, &amp;more, &amp;more_size);
    assert (rc == 0);
    zmq_msg_close (&amp;part);
} while (more);</pre>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-zmq_recv/">zmq_recv</a></b>(3) <b><a href="/docs/linux/man/3-zmq_send/">zmq_send</a></b>(3) <b><a href="/docs/linux/man/3-zmq_msg_send/">zmq_msg_send</a></b>(3) <b><a href="/docs/linux/man/3-zmq_getsockopt/">zmq_getsockopt</a></b>(3) <b><a href="/docs/linux/man/3-zmq_setsockopt/">zmq_setsockopt</a></b>(3) <b>zmq_socket</b>(7) <b><a href="/docs/linux/man/7-zmq/">zmq</a></b>(7)</p> <h2>AUTHORS</h2>
<p>This page was written by the 0MQ community. To make a change please read the 0MQ Contribution Policy at <b>http://www.zeromq.org/docs:contributing</b>.</p>

---
title: "zmq_disconnect(3)"
name: "zmq_disconnect"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zmq_disconnect/"
description: "zmq_disconnect – Disconnect a socket from an endpoint"
---

<p>zmq_disconnect – Disconnect a socket from an endpoint</p> <h2>SYNOPSIS</h2>
<pre><code>int zmq_disconnect (void *socket, const
    char *endpoint);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>zmq_disconnect()</i> function shall disconnect a socket specified by the <i>socket</i> argument from the endpoint specified by the <i>endpoint</i> argument. Note the actual disconnect system call might occur at a later time.</p>
<p>Upon disconnection the will also stop receiving messages originating from this endpoint. Moreover, the socket will no longer be able to queue outgoing messages to this endpoint. The outgoing message queue associated with the endpoint will be discarded. However, if the socket’s linger period is non-zero, libzmq will still attempt to transmit these discarded messages, until the linger period expires.</p>
<p>The <i>endpoint</i> argument is as described in <b><a href="/docs/linux/man/3-zmq_connect/">zmq_connect</a></b>(3)</p>

<p><br/>
<b>Note</b></p><p>The default setting of <i>ZMQ_LINGER</i> does not discard unsent messages; this behaviour may cause the application to block when calling <i>zmq_ctx_term()</i>. For details refer to <b><a href="/docs/linux/man/3-zmq_setsockopt/">zmq_setsockopt</a></b>(3) and <b><a href="/docs/linux/man/3-zmq_ctx_term/">zmq_ctx_term</a></b>(3).</p>
 <h2>RETURN VALUE</h2>
<p>The <i>zmq_disconnect()</i> function shall return zero if successful. Otherwise it shall return -1 and set <i>errno</i> to one of the values defined below.</p> <h2>ERRORS</h2>
<p><b>EINVAL</b></p>
<p>The endpoint supplied is invalid.</p>
<p><b>ETERM</b></p>
<p>The 0MQ <i>context</i> associated with the specified <i>socket</i> was terminated.</p>
<p><b>ENOTSOCK</b></p>
<p>The provided <i>socket</i> was invalid.</p>
<p><b>ENOENT</b></p>
<p>The provided endpoint is not in use by the socket.</p> <h2>EXAMPLE</h2>
<p><b>Connecting a subscriber socket to an in-process and a TCP transport</b>.</p>
 <pre>/* Create a ZMQ_SUB socket */
void *socket = zmq_socket (context, ZMQ_SUB);
assert (socket);
/* Connect it to the host server001, port 5555 using a TCP transport */
rc = zmq_connect (socket, &quot;tcp://server001:5555&quot;);
assert (rc == 0);
/* Disconnect from the previously connected endpoint */
rc = zmq_disconnect (socket, &quot;tcp://server001:5555&quot;);
assert (rc == 0);</pre>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-zmq_connect/">zmq_connect</a></b>(3) <b><a href="/docs/linux/man/3-zmq_socket/">zmq_socket</a></b>(3) <b><a href="/docs/linux/man/7-zmq/">zmq</a></b>(7)</p> <h2>AUTHORS</h2>
<p>This page was written by the 0MQ community. To make a change please read the 0MQ Contribution Policy at <b>http://www.zeromq.org/docs:contributing</b>.</p>

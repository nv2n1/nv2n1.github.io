---
title: "zmq_unbind(3)"
name: "zmq_unbind"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zmq_unbind/"
description: "zmq_unbind – Stop accepting connections on a socket"
---

<p>zmq_unbind – Stop accepting connections on a socket</p> <h2>SYNOPSIS</h2>
<pre><code>int zmq_unbind (void *socket, const char
  *endpoint);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>zmq_unbind()</i> function shall unbind a socket specified by the <i>socket</i> argument from the endpoint specified by the <i>endpoint</i> argument.</p>
<p>Additionally the incoming message queue associated with the endpoint will be discarded. This means that after unbinding an endpoint it is possible to received messages originating from that same endpoint if they were already present in the incoming message queue before unbinding.</p>
<p>The <i>endpoint</i> argument is as described in <b><a href="/docs/linux/man/3-zmq_bind/">zmq_bind</a></b>(3)</p> <h3>Unbinding wild-card address from a socket</h3>
<p>When wild-card * <i>endpoint</i> (described in <b><a href="/docs/linux/man/7-zmq_tcp/">zmq_tcp</a></b>(7), <b><a href="/docs/linux/man/7-zmq_ipc/">zmq_ipc</a></b>(7), <b>zmq_udp</b>(7) and <b>zmq_vmci</b>(7)) was used in <i>zmq_bind()</i>, the caller should use real <i>endpoint</i> obtained from the ZMQ_LAST_ENDPOINT socket option to unbind this <i>endpoint</i> from a socket.</p> <h2>RETURN VALUE</h2>
<p>The <i>zmq_unbind()</i> function shall return zero if successful. Otherwise it shall return -1 and set <i>errno</i> to one of the values defined below.</p> <h2>ERRORS</h2>
<p><b>EINVAL</b></p>
<p>The endpoint supplied is invalid.</p>
<p><b>ETERM</b></p>
<p>The 0MQ <i>context</i> associated with the specified <i>socket</i> was terminated.</p>
<p><b>ENOTSOCK</b></p>
<p>The provided <i>socket</i> was invalid.</p>
<p><b>ENOENT</b></p>
<p>The endpoint supplied was not previously bound.</p> <h2>EXAMPLES</h2>
<p><b>Unbind a subscriber socket from a TCP transport</b>.</p>
 <pre>/* Create a ZMQ_SUB socket */
void *socket = zmq_socket (context, ZMQ_SUB);
assert (socket);
/* Connect it to the host server001, port 5555 using a TCP transport */
rc = zmq_bind (socket, &quot;tcp://127.0.0.1:5555&quot;);
assert (rc == 0);
/* Disconnect from the previously connected endpoint */
rc = zmq_unbind (socket, &quot;tcp://127.0.0.1:5555&quot;);
assert (rc == 0);</pre> <p><b>Unbind wild-card * binded socket</b>.</p>
 <pre>/* Create a ZMQ_SUB socket */
void *socket = zmq_socket (context, ZMQ_SUB);
assert (socket);
/* Bind it to the system-assigned ephemeral port using a TCP transport */
rc = zmq_bind (socket, &quot;tcp://127.0.0.1:*&quot;);
assert (rc == 0);
/* Obtain real endpoint */
const size_t buf_size = 32;
char buf[buf_size];
rc = zmq_getsockopt (socket, ZMQ_LAST_ENDPOINT, buf, (size_t *)&amp;buf_size);
assert (rc == 0);
/* Unbind socket by real endpoint */
rc = zmq_unbind (socket, buf);
assert (rc == 0);</pre>  <h2>NOTE</h2>
<p>Note that while the implementation is similar to <i>zmq_disconnect()</i>, the semantics are different and the two functions should not be used interchangeably. Bound sockets should be unbound, and connected sockets should be disconnected.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-zmq_bind/">zmq_bind</a></b>(3) <b><a href="/docs/linux/man/3-zmq_socket/">zmq_socket</a></b>(3) <b><a href="/docs/linux/man/7-zmq/">zmq</a></b>(7)</p> <h2>AUTHORS</h2>
<p>This page was written by the 0MQ community. To make a change please read the 0MQ Contribution Policy at <b>http://www.zeromq.org/docs:contributing</b>.</p>

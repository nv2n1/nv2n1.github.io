---
title: "zmq_connect_peer(3)"
name: "zmq_connect_peer"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zmq_connect_peer/"
description: "zmq_connect_peer – create outgoing connection from socket and return the connection routing id in thread-safe and atomic way."
---

<p>zmq_connect_peer – create outgoing connection from socket and return the connection routing id in thread-safe and atomic way.</p> <h2>SYNOPSIS</h2>
<pre><code>uint32_t zmq_connect_peer (void *socket, const char *endpoint);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>zmq_connect_peer()</i> function connects a <i>ZMQ_PEER</i> socket to an <i>endpoint</i> and then returns the endpoint <i>routing_id</i>.</p>
<p>The <i>endpoint</i> is a string consisting of a <i>transport</i>:// followed by an <i>address</i>. The <i>transport</i> specifies the underlying protocol to use. The <i>address</i> specifies the transport-specific address to connect to.</p>
<p>The function is supported only on the <i>ZMQ_PEER</i> socket type and would return 0 with <i>errno</i> set to <i>ENOTSUP</i> otherwise.</p>
<p>The <i>zmq_connect_peer()</i> support the following transports:</p>
<p><i>tcp</i></p>
<p>unicast transport using TCP, see <b><a href="/docs/linux/man/7-zmq_tcp/">zmq_tcp</a></b>(7)</p>
<p><i>ipc</i></p>
<p>local inter-process communication transport, see <b><a href="/docs/linux/man/7-zmq_ipc/">zmq_ipc</a></b>(7)</p>
<p><i>inproc</i></p>
<p>local in-process (inter-thread) communication transport, see <b><a href="/docs/linux/man/7-zmq_inproc/">zmq_inproc</a></b>(7)</p>
<p><i>ws</i></p>
<p>unicast transport using WebSockets, see <b>zmq_ws</b>(7)</p>
<p><i>wss</i></p>
<p>unicast transport using WebSockets over TLS, see <b>zmq_wss</b>(7)</p> <h2>RETURN VALUE</h2>
<p>The <i>zmq_connect_peer()</i> function returns the peer <i>routing_id</i> if successful. Otherwise it returns 0 and sets <i>errno</i> to one of the values defined below.</p> <h2>ERRORS</h2>
<p><b>EINVAL</b></p>
<p>The endpoint supplied is invalid.</p>
<p><b>EPROTONOSUPPORT</b></p>
<p>The requested <i>transport</i> protocol is not supported with <i>ZMQ_PEER</i>.</p>
<p><b>ENOCOMPATPROTO</b></p>
<p>The requested <i>transport</i> protocol is not compatible with the socket type.</p>
<p><b>ETERM</b></p>
<p>The 0MQ <i>context</i> associated with the specified <i>socket</i> was terminated.</p>
<p><b>ENOTSOCK</b></p>
<p>The provided <i>socket</i> was invalid.</p>
<p><b>EMTHREAD</b></p>
<p>No I/O thread is available to accomplish the task.</p>
<p><b>ENOTSUP</b></p>
<p>The socket is not of type <i>ZMQ_PEER</i>.</p>
<p><b>EFAULT</b></p>
<p>The <i>ZMQ_IMMEDIATE</i> option is set on the socket.</p> <h2>EXAMPLE</h2>
<p><b>Connecting a peer socket to a TCP transport and sending a message</b>.</p>
 <pre>/* Create a ZMQ_SUB socket */
void *socket = zmq_socket (context, ZMQ_PEER);
assert (socket);
/* Connect it to the host server001, port 5555 using a TCP transport */
uint32_t routing_id = zmq_connect (socket, &quot;tcp://server001:5555&quot;);
assert (routing_id == 0);
/* Sending a message to the peer  */
zmq_msg_t msg;
int rc = zmq_msg_init_data (&amp;msg, &quot;HELLO&quot;, 5, NULL, NULL);
assert (rc == 0);
rc = zmq_msg_set_routing_id (&amp;msg, routing_id);
assert (rc == 0);
rc = zmq_msg_send (&amp;msg, socket, 0);
assert (rc == 5);
rc = zmq_msg_close (&amp;msg);
assert (rc == 0);</pre>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-zmq_connect/">zmq_connect</a></b>(3) <b><a href="/docs/linux/man/3-zmq_bind/">zmq_bind</a></b>(3) <b><a href="/docs/linux/man/3-zmq_socket/">zmq_socket</a></b>(3) <b><a href="/docs/linux/man/7-zmq/">zmq</a></b>(7)</p> <h2>AUTHORS</h2>
<p>This page was written by the 0MQ community. To make a change please read the 0MQ Contribution Policy at <b>http://www.zeromq.org/docs:contributing</b>.</p>

---
title: "zmq_msg_routing_id(3)"
name: "zmq_msg_routing_id"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zmq_msg_routing_id/"
description: "zmq_msg_routing_id – return routing ID for message, if any"
---

<p>zmq_msg_routing_id – return routing ID for message, if any</p> <h2>SYNOPSIS</h2>
<pre><code>uint32_t zmq_msg_routing_id (zmq_msg_t *message);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>zmq_msg_routing_id()</i> function returns the routing ID for the message, if any. The routing ID is set on all messages received from a <i>ZMQ_SERVER</i> socket. To send a message to a <i>ZMQ_SERVER</i> socket you must set the routing ID of a connected <i>ZMQ_CLIENT</i> peer. Routing IDs are transient.</p> <h2>RETURN VALUE</h2>
<p>The <i>zmq_msg_routing_id()</i> function shall return zero if there is no routing ID, otherwise it shall return an unsigned 32-bit integer greater than zero.</p> <h2>EXAMPLE</h2>
<p><b>Receiving a client message and routing ID</b>.</p>
 <pre>void *ctx = zmq_ctx_new ();
assert (ctx);
void *server = zmq_socket (ctx, ZMQ_SERVER);
assert (server);
int rc = zmq_bind (server, &quot;tcp://127.0.0.1:8080&quot;);
assert (rc == 0);
zmq_msg_t message;
rc = zmq_msg_init (&amp;message);
assert (rc == 0);
//  Receive a message from socket
rc = zmq_msg_recv (server, &amp;message, 0);
assert (rc != -1);
uint32_t routing_id = zmq_msg_routing_id (&amp;message);
assert (routing_id);</pre>  <h2>SEE ALSO</h2>
<p><b>zmq_msg_set_routing_id</b>(3)</p> <h2>AUTHORS</h2>
<p>This page was written by the 0MQ community. To make a change please read the 0MQ Contribution Policy at <b>http://www.zeromq.org/docs:contributing</b>.</p>

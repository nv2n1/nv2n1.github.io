---
title: "zmq_msg_set_routing_id(3)"
name: "zmq_msg_set_routing_id"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zmq_msg_set_routing_id/"
description: "zmq_msg_set_routing_id – set routing ID property on message"
---

<p>zmq_msg_set_routing_id – set routing ID property on message</p> <h2>SYNOPSIS</h2>
<pre><code>int zmq_msg_set_routing_id (zmq_msg_t *message, uint32_t routing_id);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>zmq_msg_set_routing_id()</i> function sets the <i>routing_id</i> specified, on the the message pointed to by the <i>message</i> argument. The <i>routing_id</i> must be greater than zero. To get a valid routing ID, you must receive a message from a <i>ZMQ_SERVER</i> socket, and use the libzmq:zmq_msg_routing_id method. Routing IDs are transient.</p> <h2>RETURN VALUE</h2>
<p>The <i>zmq_msg_set_routing_id()</i> function shall return zero if successful. Otherwise it shall return -1 and set <i>errno</i> to one of the values defined below.</p> <h2>ERRORS</h2>
<p><b>EINVAL</b></p>
<p>The provided <i>routing_id</i> is zero.</p> <h2>SEE ALSO</h2>
<p><b>zmq_msg_routing_id</b>(3) <b><a href="/docs/linux/man/7-zmq/">zmq</a></b>(7)</p> <h2>AUTHORS</h2>
<p>This page was written by the 0MQ community. To make a change please read the 0MQ Contribution Policy at <b>http://www.zeromq.org/docs:contributing</b>.</p>

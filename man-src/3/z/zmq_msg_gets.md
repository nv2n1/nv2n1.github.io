---
title: "zmq_msg_gets(3)"
name: "zmq_msg_gets"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zmq_msg_gets/"
description: "zmq_msg_gets – get message metadata property"
---

<p>zmq_msg_gets – get message metadata property</p> <h2>SYNOPSIS</h2>
<pre><code>const char *zmq_msg_gets (zmq_msg_t
    *message, const char
    *property);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>zmq_msg_gets()</i> function shall return the string value for the metadata property specified by the <i>property</i> argument for the message pointed to by the <i>message</i> argument. Both the <i>property</i> argument and the <i>value</i> shall be NULL-terminated UTF8-encoded strings.</p>
<p>Metadata is defined on a per-connection basis during the ZeroMQ connection handshake as specified in &lt;rfc.zeromq.org/spec:37&gt;. Applications can set metadata properties using <b><a href="/docs/linux/man/3-zmq_setsockopt/">zmq_setsockopt</a></b>(3) option ZMQ_METADATA. Application metadata properties must be prefixed with <i>X-</i>.</p>
<p>In addition to application metadata, the following ZMTP properties can be retrieved with the <i>zmq_msg_gets()</i> function:</p>
 <pre>Socket-Type
Routing-Id</pre> <p>Note: <i>Identity</i> is a deprecated alias for <i>Routing-Id</i>.</p>
<p>Additionally, when available for the underlying transport, the <b>Peer-Address</b> property will return the IP address of the remote endpoint as returned by getnameinfo(2).</p>
<p>The names of these properties are also defined in <i>zmq.h</i> as <i>ZMQ_MSG_PROPERTY_SOCKET_TYPE</i> <i>ZMQ_MSG_PROPERTY_ROUTING_ID</i>, and <i>ZMQ_MSG_PROPERTY_PEER_ADDRESS</i>. Currently, these definitions are only available as a DRAFT API.</p>
<p>Other properties may be defined based on the underlying security mechanism, see ZAP authenticated connection sample below.</p> <h2>RETURN VALUE</h2>
<p>The <i>zmq_msg_gets()</i> function shall return the string value for the property if successful. Otherwise it shall return NULL and set <i>errno</i> to one of the values defined below. The caller shall not modify or free the returned value, which shall be owned by the message. The encoding of the property and value shall be UTF8.</p> <h2>ERRORS</h2>
<p><b>EINVAL</b></p>
<p>The requested <i>property</i> is unknown.</p> <h2>EXAMPLE</h2>
<p><b>Getting the ZAP authenticated user id for a message:</b>.</p>
 <pre>zmq_msg_t msg;
zmq_msg_init (&amp;msg);
rc = zmq_msg_recv (&amp;msg, dealer, 0);
assert (rc != -1);
const char *user_id = zmq_msg_gets (&amp;msg, ZMQ_MSG_PROPERTY_USER_ID);
zmq_msg_close (&amp;msg);</pre>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-zmq/">zmq</a></b>(7) <b><a href="/docs/linux/man/3-zmq_setsockopt/">zmq_setsockopt</a></b>(3)</p> <h2>AUTHORS</h2>
<p>This page was written by the 0MQ community. To make a change please read the 0MQ Contribution Policy at <b>http://www.zeromq.org/docs:contributing</b>.</p>

---
title: "zmq_inproc(7)"
name: "zmq_inproc"
section: "7"
letter: "z"
url: "/docs/linux/man/7-zmq_inproc/"
description: "zmq_inproc – 0MQ local in-process (inter-thread) communication transport"
---

<p>zmq_inproc – 0MQ local in-process (inter-thread) communication transport</p> <h2>SYNOPSIS</h2>
<p>The in-process transport passes messages via memory directly between threads sharing a single 0MQ context.</p><p>Note</p><p>No I/O threads are involved in passing messages using the inproc transport. Therefore, if you are using a 0MQ context for in-process messaging only you can initialise the context with zero I/O threads. See zmq_init(3) for details.</p><h2>ADDRESSING</h2>
<p>A 0MQ endpoint is a string consisting of a <i>transport</i>:// followed by an <i>address</i>. The <i>transport</i> specifies the underlying protocol to use. The <i>address</i> specifies the transport-specific address to connect to.</p>
<p>For the in-process transport, the transport is inproc, and the meaning of the <i>address</i> part is defined below.</p> <h3>Assigning a local address to a socket</h3>
<p>When assigning a local address to a <i>socket</i> using <i>zmq_bind()</i> with the <i>inproc</i> transport, the <i>endpoint</i> shall be interpreted as an arbitrary string identifying the <i>name</i> to create. The <i>name</i> must be unique within the 0MQ <i>context</i> associated with the <i>socket</i> and may be up to 256 characters in length. No other restrictions are placed on the format of the <i>name</i>.</p> <h3>Connecting a socket</h3>
<p>When connecting a <i>socket</i> to a peer address using <i>zmq_connect()</i> with the <i>inproc</i> transport, the <i>endpoint</i> shall be interpreted as an arbitrary string identifying the <i>name</i> to connect to. Before version 4.0 he <i>name</i> must have been previously created by assigning it to at least one <i>socket</i> within the same 0MQ <i>context</i> as the <i>socket</i> being connected. Since version 4.0 the order of <i>zmq_bind()</i> and <i>zmq_connect()</i> does not matter just like for the tcp transport type.</p> <h2>EXAMPLES</h2>
<p><b>Assigning a local address to a socket</b>.</p>
 <pre>//  Assign the in-process name &quot;#1&quot;
rc = zmq_bind(socket, &quot;inproc://#1&quot;);
assert (rc == 0);
//  Assign the in-process name &quot;my-endpoint&quot;
rc = zmq_bind(socket, &quot;inproc://my-endpoint&quot;);
assert (rc == 0);</pre> <p><b>Connecting a socket</b>.</p>
 <pre>//  Connect to the in-process name &quot;#1&quot;
rc = zmq_connect(socket, &quot;inproc://#1&quot;);
assert (rc == 0);
//  Connect to the in-process name &quot;my-endpoint&quot;
rc = zmq_connect(socket, &quot;inproc://my-endpoint&quot;);
assert (rc == 0);</pre>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-zmq_bind/">zmq_bind</a></b>(3) <b><a href="/docs/linux/man/3-zmq_connect/">zmq_connect</a></b>(3) <b><a href="/docs/linux/man/7-zmq_ipc/">zmq_ipc</a></b>(7) <b><a href="/docs/linux/man/7-zmq_tcp/">zmq_tcp</a></b>(7) <b><a href="/docs/linux/man/7-zmq_pgm/">zmq_pgm</a></b>(7) <b>zmq_vmci</b>(7) <b><a href="/docs/linux/man/7-zmq/">zmq</a></b>(7)</p> <h2>AUTHORS</h2>
<p>This page was written by the 0MQ community. To make a change please read the 0MQ Contribution Policy at <b>http://www.zeromq.org/docs:contributing</b>.</p>

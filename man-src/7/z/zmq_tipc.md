---
title: "zmq_tipc(7)"
name: "zmq_tipc"
section: "7"
letter: "z"
url: "/docs/linux/man/7-zmq_tipc/"
description: "zmq_tipc – 0MQ unicast transport using TIPC"
---

<p>zmq_tipc – 0MQ unicast transport using TIPC</p> <h2>SYNOPSIS</h2>
<pre><code>TIPC is a cluster IPC protocol with a location transparent
    addressing scheme.</code></pre><h2>ADDRESSING</h2>
<p>A 0MQ endpoint is a string consisting of a <i>transport</i>:// followed by an <i>address</i>. The <i>transport</i> specifies the underlying protocol to use. The <i>address</i> specifies the transport-specific address to connect to.</p>
<p>For the TIPC transport, the transport is tipc, and the meaning of the <i>address</i> part is defined below.</p> <h3>Assigning a port name to a socket</h3>
<p>When assigning a port name to a socket using <i>zmq_bind()</i> with the <i>tipc</i> transport, the <i>endpoint</i> is defined in the form: {type, lower, upper}</p>

<p>•Type is the numerical (u32) ID of your service.</p>

<p>•Lower and Upper specify a range for your service.</p>
<p>Publishing the same service with overlapping lower/upper ID’s will cause connection requests to be distributed over these in a round-robin manner.</p> <h3>Connecting a socket</h3>
<p>When connecting a socket to a peer address using <i>zmq_connect()</i> with the <i>tipc</i> transport, the <i>endpoint</i> shall be interpreted as a service ID, followed by a comma and the instance ID.</p>
<p>The instance ID must be within the lower/upper range of a published port name for the endpoint to be valid.</p> <h2>EXAMPLES</h2>
<p><b>Assigning a local address to a socket</b>.</p>
 <pre>//  Publish TIPC service ID 5555
rc = zmq_bind(socket, &quot;tipc://{5555,0,0}&quot;);
assert (rc == 0);
//  Publish TIPC service ID 5555 with a service range of 0-100
rc = zmq_bind(socket, &quot;tipc://{5555,0,100}&quot;);
assert (rc == 0);</pre> <p><b>Connecting a socket</b>.</p>
 <pre>//  Connect to service 5555 instance id 50
rc = zmq_connect(socket, &quot;tipc://{5555,50}&quot;);
assert (rc == 0);</pre>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-zmq_bind/">zmq_bind</a></b>(3) <b><a href="/docs/linux/man/3-zmq_connect/">zmq_connect</a></b>(3) <b><a href="/docs/linux/man/7-zmq_tcp/">zmq_tcp</a></b>(7) <b><a href="/docs/linux/man/7-zmq_pgm/">zmq_pgm</a></b>(7) <b><a href="/docs/linux/man/7-zmq_ipc/">zmq_ipc</a></b>(7) <b><a href="/docs/linux/man/7-zmq_inproc/">zmq_inproc</a></b>(7) <b>zmq_vmci</b>(7) <b><a href="/docs/linux/man/7-zmq/">zmq</a></b>(7)</p> <h2>AUTHORS</h2>
<p>This page was written by the 0MQ community. To make a change please read the 0MQ Contribution Policy at <b>http://www.zeromq.org/docs:contributing</b>.</p>

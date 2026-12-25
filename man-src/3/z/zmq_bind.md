---
title: "zmq_bind(3)"
name: "zmq_bind"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zmq_bind/"
description: "zmq_bind – accept incoming connections on a socket"
---

<p>zmq_bind – accept incoming connections on a socket</p> <h2>SYNOPSIS</h2>
<pre><code>int zmq_bind (void *socket, const char
    *endpoint);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>zmq_bind()</i> function binds the <i>socket</i> to a local <i>endpoint</i> and then accepts incoming connections on that endpoint.</p>
<p>The <i>endpoint</i> is a string consisting of a <i>transport</i>:// followed by an <i>address</i>. The <i>transport</i> specifies the underlying protocol to use. The <i>address</i> specifies the transport-specific address to bind to.</p>
<p>0MQ provides the the following transports:</p>
<p><i>tcp</i></p>
<p>unicast transport using TCP, see <b><a href="/docs/linux/man/7-zmq_tcp/">zmq_tcp</a></b>(7)</p>
<p><i>ipc</i></p>
<p>local inter-process communication transport, see <b><a href="/docs/linux/man/7-zmq_ipc/">zmq_ipc</a></b>(7)</p>
<p><i>inproc</i></p>
<p>local in-process (inter-thread) communication transport, see <b><a href="/docs/linux/man/7-zmq_inproc/">zmq_inproc</a></b>(7)</p>
<p><i>pgm</i>, <i>epgm</i></p>
<p>reliable multicast transport using PGM, see <b><a href="/docs/linux/man/7-zmq_pgm/">zmq_pgm</a></b>(7)</p>
<p><i>vmci</i></p>
<p>virtual machine communications interface (VMCI), see <b>zmq_vmci</b>(7)</p>
<p><i>udp</i></p>
<p>unreliable unicast and multicast using UDP, see <b>zmq_udp</b>(7)</p>
<p>Every 0MQ socket type except <i>ZMQ_PAIR</i> and <i>ZMQ_CHANNEL</i> supports one-to-many and many-to-one semantics. The precise semantics depend on the socket type and are defined in <b><a href="/docs/linux/man/3-zmq_socket/">zmq_socket</a></b>(3).</p>
<p>The <i>ipc</i>, <i>tcp</i>, <i>vmci</i> and <i>udp</i> transports accept wildcard addresses: see <b><a href="/docs/linux/man/7-zmq_ipc/">zmq_ipc</a></b>(7), <b><a href="/docs/linux/man/7-zmq_tcp/">zmq_tcp</a></b>(7), <b>zmq_vmci</b>(7) and <b>zmq_udp</b>(7) for details.</p>

<p><br/>
<b>Note</b></p><p>the address syntax may be different for <i>zmq_bind()</i> and <i>zmq_connect()</i> especially for the <i>tcp</i>, <i>pgm</i> and <i>epgm</i> transports.</p>
 
<p><br/>
<b>Note</b></p><p>following a <i>zmq_bind()</i>, the socket enters a <i>mute</i> state unless or until at least one incoming or outgoing connection is made, at which point the socket enters a <i>ready</i> state. In the mute state, the socket blocks or drops messages according to the socket type, as defined in <b><a href="/docs/linux/man/3-zmq_socket/">zmq_socket</a></b>(3). By contrast, following a libzmq:zmq_connect[3], the socket enters the <i>ready</i> state.</p>
 <h2>RETURN VALUE</h2>
<p>The <i>zmq_bind()</i> function returns zero if successful. Otherwise it returns -1 and sets <i>errno</i> to one of the values defined below.</p> <h2>ERRORS</h2>
<p><b>EINVAL</b></p>
<p>The endpoint supplied is invalid.</p>
<p><b>EPROTONOSUPPORT</b></p>
<p>The requested <i>transport</i> protocol is not supported.</p>
<p><b>ENOCOMPATPROTO</b></p>
<p>The requested <i>transport</i> protocol is not compatible with the socket type.</p>
<p><b>EADDRINUSE</b></p>
<p>The requested <i>address</i> is already in use.</p>
<p><b>EADDRNOTAVAIL</b></p>
<p>The requested <i>address</i> was not local.</p>
<p><b>ENODEV</b></p>
<p>The requested <i>address</i> specifies a nonexistent interface.</p>
<p><b>ETERM</b></p>
<p>The 0MQ <i>context</i> associated with the specified <i>socket</i> was terminated.</p>
<p><b>ENOTSOCK</b></p>
<p>The provided <i>socket</i> was invalid.</p>
<p><b>EMTHREAD</b></p>
<p>No I/O thread is available to accomplish the task.</p> <h2>EXAMPLE</h2>
<p><b>Binding a publisher socket to an in-process and a TCP transport</b>.</p>
 <pre>/* Create a ZMQ_PUB socket */
void *socket = zmq_socket (context, ZMQ_PUB);
assert (socket);
/* Bind it to a in-process transport with the address 'my_publisher' */
int rc = zmq_bind (socket, &quot;inproc://my_publisher&quot;);
assert (rc == 0);
/* Bind it to a TCP transport on port 5555 of the 'eth0' interface */
rc = zmq_bind (socket, &quot;tcp://eth0:5555&quot;);
assert (rc == 0);</pre>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-zmq_connect/">zmq_connect</a></b>(3) <b><a href="/docs/linux/man/3-zmq_socket/">zmq_socket</a></b>(3) <b><a href="/docs/linux/man/7-zmq/">zmq</a></b>(7)</p> <h2>AUTHORS</h2>
<p>This page was written by the 0MQ community. To make a change please read the 0MQ Contribution Policy at <b>http://www.zeromq.org/docs:contributing</b>.</p>

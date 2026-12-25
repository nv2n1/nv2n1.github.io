---
title: "zmq_connect(3)"
name: "zmq_connect"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zmq_connect/"
description: "zmq_connect – create outgoing connection from socket"
---

<p>zmq_connect – create outgoing connection from socket</p> <h2>SYNOPSIS</h2>
<pre><code>int zmq_connect (void *socket, const char
    *endpoint);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>zmq_connect()</i> function connects the <i>socket</i> to an <i>endpoint</i> and then accepts incoming connections on that endpoint.</p>
<p>The <i>endpoint</i> is a string consisting of a <i>transport</i>:// followed by an <i>address</i>. The <i>transport</i> specifies the underlying protocol to use. The <i>address</i> specifies the transport-specific address to connect to.</p>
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

<p><br/>
<b>Note</b></p><p>for most transports and socket types the connection is not performed immediately but as needed by 0MQ. Thus a successful call to <i>zmq_connect()</i> does not mean that the connection was or could actually be established. Because of this, for most transports and socket types the order in which a <i>server</i> socket is bound and a <i>client</i> socket is connected to it does not matter. The <i>ZMQ_PAIR</i> and <i>ZMQ_CHANNEL</i> sockets are an exception, as they do not automatically reconnect to endpoints.</p>
 
<p><br/>
<b>Note</b></p><p>following a <i>zmq_connect()</i>, for socket types except for ZMQ_ROUTER, the socket enters its normal <i>ready</i> state. By contrast, following a <i>zmq_bind()</i> alone, the socket enters a <i>mute</i> state in which the socket blocks or drops messages according to the socket type, as defined in <b><a href="/docs/linux/man/3-zmq_socket/">zmq_socket</a></b>(3). A ZMQ_ROUTER socket enters its normal <i>ready</i> state for a specific peer only when handshaking is complete for that peer, which may take an arbitrary time.</p>
 
<p><br/>
<b>Note</b></p><p>for some socket types, multiple connections to the same endpoint don’t really make sense (see <b>https://github.com/zeromq/libzmq/issues/788</b>). For those socket types, any attempt to connect to an already connected endpoint is silently ignored (i.e., returns zero). This behavior applies to ZMQ_DEALER, ZMQ_SUB, ZMQ_PUB, and ZMQ_REQ socket types.</p>
 <h2>RETURN VALUE</h2>
<p>The <i>zmq_connect()</i> function returns zero if successful. Otherwise it returns -1 and sets <i>errno</i> to one of the values defined below.</p> <h2>ERRORS</h2>
<p><b>EINVAL</b></p>
<p>The endpoint supplied is invalid.</p>
<p><b>EPROTONOSUPPORT</b></p>
<p>The requested <i>transport</i> protocol is not supported.</p>
<p><b>ENOCOMPATPROTO</b></p>
<p>The requested <i>transport</i> protocol is not compatible with the socket type.</p>
<p><b>ETERM</b></p>
<p>The 0MQ <i>context</i> associated with the specified <i>socket</i> was terminated.</p>
<p><b>ENOTSOCK</b></p>
<p>The provided <i>socket</i> was invalid.</p>
<p><b>EMTHREAD</b></p>
<p>No I/O thread is available to accomplish the task.</p> <h2>EXAMPLE</h2>
<p><b>Connecting a subscriber socket to an in-process and a TCP transport</b>.</p>
 <pre>/* Create a ZMQ_SUB socket */
void *socket = zmq_socket (context, ZMQ_SUB);
assert (socket);
/* Connect it to an in-process transport with the address 'my_publisher' */
int rc = zmq_connect (socket, &quot;inproc://my_publisher&quot;);
assert (rc == 0);
/* Connect it to the host server001, port 5555 using a TCP transport */
rc = zmq_connect (socket, &quot;tcp://server001:5555&quot;);
assert (rc == 0);</pre>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-zmq_bind/">zmq_bind</a></b>(3) <b><a href="/docs/linux/man/3-zmq_socket/">zmq_socket</a></b>(3) <b><a href="/docs/linux/man/7-zmq/">zmq</a></b>(7)</p> <h2>AUTHORS</h2>
<p>This page was written by the 0MQ community. To make a change please read the 0MQ Contribution Policy at <b>http://www.zeromq.org/docs:contributing</b>.</p>

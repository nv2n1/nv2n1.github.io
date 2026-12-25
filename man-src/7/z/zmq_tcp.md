---
title: "zmq_tcp(7)"
name: "zmq_tcp"
section: "7"
letter: "z"
url: "/docs/linux/man/7-zmq_tcp/"
description: "zmq_tcp – 0MQ unicast transport using TCP"
---

<p>zmq_tcp – 0MQ unicast transport using TCP</p> <h2>SYNOPSIS</h2>
<pre><code>TCP is an ubiquitous, reliable, unicast transport. When connecting
    distributed applications over a network with 0MQ, using the TCP transport
    will likely be your first choice.</code></pre><h2>ADDRESSING</h2>
<p>A 0MQ endpoint is a string consisting of a <i>transport</i>:// followed by an <i>address</i>. The <i>transport</i> specifies the underlying protocol to use. The <i>address</i> specifies the transport-specific address to connect to.</p>
<p>For the TCP transport, the transport is tcp, and the meaning of the <i>address</i> part is defined below.</p> <h3>Assigning a local address to a socket</h3>
<p>When assigning a local address to a socket using <i>zmq_bind()</i> with the <i>tcp</i> transport, the <i>endpoint</i> shall be interpreted as an <i>interface</i> followed by a colon and the TCP port number to use.</p>
<p>An <i>interface</i> may be specified by either of the following:</p>

<p>•The wild-card *, meaning all available interfaces.</p>

<p>•The primary IPv4 or IPv6 address assigned to the interface, in its numeric representation.</p>

<p>•The non-portable interface name as defined by the operating system.</p>
<p>The TCP port number may be specified by:</p>

<p>•A numeric value, usually above 1024 on POSIX systems.</p>

<p>•The wild-card *, meaning a system-assigned ephemeral port.</p>
<p>When using ephemeral ports, the caller should retrieve the actual assigned port using the ZMQ_LAST_ENDPOINT socket option. See <b><a href="/docs/linux/man/3-zmq_getsockopt/">zmq_getsockopt</a></b>(3) for details.</p> <h3>Unbinding wild-card address from a socket</h3>
<p>When wild-card * <i>endpoint</i> was used in <i>zmq_bind()</i>, the caller should use real <i>endpoint</i> obtained from the ZMQ_LAST_ENDPOINT socket option to unbind this <i>endpoint</i> from a socket using <i>zmq_unbind()</i>.</p> <h3>Connecting a socket</h3>
<p>When connecting a socket to a peer address using <i>zmq_connect()</i> with the <i>tcp</i> transport, the <i>endpoint</i> shall be interpreted as a <i>peer address</i> followed by a colon and the TCP port number to use. You can optionally specify a <i>source_endpoint</i> which will be used as the source address for your connection; tcp://<i>source_endpoint</i>;'endpoint', see the <i>interface</i> description above for details.</p>
<p>A <i>peer address</i> may be specified by either of the following:</p>

<p>•The DNS name of the peer.</p>

<p>•The IPv4 or IPv6 address of the peer, in its numeric representation.</p>
<p>Note: A description of the ZeroMQ Message Transport Protocol (ZMTP) which is used by the TCP transport can be found at <b>http://rfc.zeromq.org/spec:23</b></p> <h2>HWM</h2>
<p>For the TCP transport, the high water mark (HWM) mechanism works in conjunction with the TCP socket buffers handled at OS level. Depending on the OS and several other factors the size of such TCP buffers will be different. Moreover TCP buffers provided by the OS will accommodate a varying number of messages depending on the size of messages (unlike ZMQ HWM settings the TCP socket buffers are measured in bytes and not messages).</p>
<p>This may result in apparently inexplicable behaviors: e.g., you may expect that setting ZMQ_SNDHWM to 100 on a socket using TCP transport will have the effect of blocking the transmission of the 101-th message if the receiver is slow. This is very unlikely when using TCP transport since OS TCP buffers will typically provide enough buffering to allow you sending much more than 100 messages.</p>
<p>Of course if the receiver is slow, transmitting on a TCP ZMQ socket will eventually trigger the &quot;mute state&quot; of the socket; simply don’t rely on the exact HWM value.</p>
<p>Obviously the same considerations apply for the receive HWM (see ZMQ_RCVHWM).</p> <h2>EXAMPLES</h2>
<p><b>Assigning a local address to a socket</b>.</p>
 <pre>//  TCP port 5555 on all available interfaces
rc = zmq_bind(socket, &quot;tcp://*:5555&quot;);
assert (rc == 0);
//  TCP port 5555 on the local loop-back interface on all platforms
rc = zmq_bind(socket, &quot;tcp://127.0.0.1:5555&quot;);
assert (rc == 0);
//  TCP port 5555 on the first Ethernet network interface on Linux
rc = zmq_bind(socket, &quot;tcp://eth0:5555&quot;);
assert (rc == 0);</pre> <p><b>Connecting a socket</b>.</p>
 <pre>//  Connecting using an IP address
rc = zmq_connect(socket, &quot;tcp://192.168.1.1:5555&quot;);
assert (rc == 0);
//  Connecting using a DNS name
rc = zmq_connect(socket, &quot;tcp://server1:5555&quot;);
assert (rc == 0);
//  Connecting using a DNS name and bind to eth1
rc = zmq_connect(socket, &quot;tcp://eth1:0;server1:5555&quot;);
assert (rc == 0);
//  Connecting using a IP address and bind to an IP address
rc = zmq_connect(socket, &quot;tcp://192.168.1.17:5555;192.168.1.1:5555&quot;);
assert (rc == 0);</pre>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-zmq_bind/">zmq_bind</a></b>(3) <b><a href="/docs/linux/man/3-zmq_connect/">zmq_connect</a></b>(3) <b><a href="/docs/linux/man/7-zmq_pgm/">zmq_pgm</a></b>(7) <b><a href="/docs/linux/man/7-zmq_ipc/">zmq_ipc</a></b>(7) <b><a href="/docs/linux/man/7-zmq_inproc/">zmq_inproc</a></b>(7) <b>zmq_vmci</b>(7) <b><a href="/docs/linux/man/7-zmq/">zmq</a></b>(7)</p> <h2>AUTHORS</h2>
<p>This page was written by the 0MQ community. To make a change please read the 0MQ Contribution Policy at <b>http://www.zeromq.org/docs:contributing</b>.</p>

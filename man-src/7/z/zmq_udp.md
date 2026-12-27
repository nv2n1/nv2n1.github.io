---
title: "zmq_udp(7)"
name: "zmq_udp"
section: "7"
letter: "z"
url: "/docs/linux/man/7-zmq_udp/"
description: "zmq_udp – 0MQ UDP multicast and unicast transport"
---

<p>zmq_udp – 0MQ UDP multicast and unicast transport</p> <h2>SYNOPSIS</h2>
<p>UDP is unreliable protocol transport of data over IP networks. UDP support both unicast and multicast communication.</p><h2>DESCRIPTION</h2>
<p>UDP transport can only be used with the <i>ZMQ_RADIO</i> and <i>ZMQ_DISH</i> socket types.</p> <h2>ADDRESSING</h2>
<p>A 0MQ endpoint is a string consisting of a <i>transport</i>:// followed by an <i>address</i>. The <i>transport</i> specifies the underlying protocol to use. The <i>address</i> specifies the transport-specific address to connect to.</p>
<p>For the UDP transport, the transport is udp. The meaning of the <i>address</i> part is defined below.</p> <h2>BINDING A SOCKET</h2>
<p>With <i>udp</i> we can only bind the <i>ZMQ_DISH</i> socket type. When binding a socket using <i>zmq_bind()</i> with the <i>udp</i> transport the <i>endpoint</i> shall be interpreted as an <i>interface</i> followed by a colon and the UDP port number to use.</p>
<p>An <i>interface</i> may be specified by either of the following:</p>

<p>•The wild-card *, meaning all available interfaces.</p>

<p>•The name of the network interface (i.e. eth0, lo, wlan0 etc...)</p>

<p>•The primary address assigned to the interface, in its numeric representation.</p>

<p>•Multicast address in its numeric representation the socket should join.</p>
<p>The UDP port number may be specified a numeric value, usually above 1024 on POSIX systems.</p> <h2>CONNECTING A SOCKET</h2>
<p>With <i>udp</i> we can only connect the <i>ZMQ_RADIO</i> socket type. When connecting a socket to a peer address using <i>zmq_connect()</i> with the <i>udp</i> transport, the <i>endpoint</i> shall be interpreted as a <i>peer address</i> followed by a colon and the UDP port number to use.</p>
<p>A <i>peer address</i> may be specified by either of the following:</p>

<p>•The IPv4 or IPv6 address of the peer, in its numeric representation or using its hostname.</p>

<p>•Multicast address in its numeric representation.</p> <h2>EXAMPLES</h2>
<p><b>Binding a socket</b>.</p>
 <pre>//  Unicast - UDP port 5555 on all available interfaces
rc = zmq_bind(dish, &quot;udp://*:5555&quot;);
assert (rc == 0);
//  Unicast - UDP port 5555 on the local loop-back interface
rc = zmq_bind(dish, &quot;udp://127.0.0.1:5555&quot;);
assert (rc == 0);
//  Unicast - UDP port 5555 on interface eth1
rc = zmq_bind(dish, &quot;udp://eth1:5555&quot;);
assert (rc == 0);
//  Multicast - UDP port 5555 on a Multicast address
rc = zmq_bind(dish, &quot;udp://239.0.0.1:5555&quot;);
assert (rc == 0);
//  Same as above but joining only on interface eth0
rc = zmq_bind(dish, &quot;udp://eth0;239.0.0.1:5555&quot;);
assert (rc == 0);
//  Same as above using IPv6 multicast
rc = zmq_bind(dish, &quot;udp://eth0;[ff02::1]:5555&quot;);
assert (rc == 0);</pre> <p><b>Connecting a socket</b>.</p>
 <pre>//  Connecting using an Unicast IP address
rc = zmq_connect(radio, &quot;udp://192.168.1.1:5555&quot;);
assert (rc == 0);
//  Connecting using a Multicast address
rc = zmq_connect(socket, &quot;udp://239.0.0.1:5555);
assert (rc == 0);
//  Connecting using a Multicast address using local interface wlan0
rc = zmq_connect(socket, &quot;udp://wlan0;239.0.0.1:5555);
assert (rc == 0);
//  Connecting to IPv6 multicast
rc = zmq_connect(socket, &quot;udp://[ff02::1]:5555);
assert (rc == 0);</pre>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-zmq_connect/">zmq_connect</a></b>(3) <b><a href="/docs/linux/man/3-zmq_setsockopt/">zmq_setsockopt</a></b>(3) <b><a href="/docs/linux/man/7-zmq_tcp/">zmq_tcp</a></b>(7) <b><a href="/docs/linux/man/7-zmq_ipc/">zmq_ipc</a></b>(7) <b><a href="/docs/linux/man/7-zmq_inproc/">zmq_inproc</a></b>(7) <b>zmq_vmci</b>(7) <b><a href="/docs/linux/man/7-zmq/">zmq</a></b>(7)</p> <h2>AUTHORS</h2>
<p>This page was written by the 0MQ community. To make a change please read the 0MQ Contribution Policy at <b>http://www.zeromq.org/docs:contributing</b>.</p>

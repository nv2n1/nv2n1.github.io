---
title: "DualUDPIPv4Socket(3)"
name: "dualudpipv4socket"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dualudpipv4socket/"
description: "DualUDPIPv4Socket – A socket class based on two UDP/IPv4 sockets."
---

<p>DualUDPIPv4Socket – A socket class based on two UDP/IPv4 sockets.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;channel.h&gt;</code></pre><h2>Detailed Description</h2>
<p>A socket class based on two UDP/IPv4 sockets.</p>
<p>Defines a communication channel for RTP data and/or RTCP streams. Sockets used to instantiate this template must define a framing mechanism (UDP does not need any addition, TCP does).</p>

<p>This class implements a socket as a pair of UDP/IPv4 sockets, alllowing both transmission and reception of packets in unicast as well as multicast mode. The implementation of this class relies on the Common C++ UDPSocket class but provides the interface needed by a ccRTP stack.</p>

<p>Normally, RTP stacks will use two objects of this class, one for RTP data packets transmission/reception and other for RTCP (control) transmission/reception.</p>

<p><b>Author</b></p>
<p>Federico Montesino Pouzols fedemp@altern.org</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for ccRTP from the source code.</p>

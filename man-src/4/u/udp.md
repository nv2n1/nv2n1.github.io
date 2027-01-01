---
title: "udp(4)"
name: "udp"
section: "4"
letter: "u"
url: "/docs/linux/man/4-udp/"
description: "udp – Internet User Datagram Protocol"
---

<p><code>udp</code> – Internet User Datagram Protocol</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;sys/socket.h&gt;
#include &lt;netinet/in.h&gt;
int
socket(AF_INET, SOCK_DGRAM, 0);</code></pre><h2>DESCRIPTION</h2>
<p>UDP is a simple, unreliable datagram protocol which is used to support the <code>SOCK_DGRAM</code> abstraction for the Internet protocol family. UDP sockets are connectionless, and are normally used with the <a href="/docs/linux/man/2-sendto/">sendto</a>(2) and <a href="/docs/linux/man/2-recvfrom/">recvfrom</a>(2) calls, though the <a href="/docs/linux/man/2-connect/">connect</a>(2) call may also be used to fix the destination for future packets (in which case the <a href="/docs/linux/man/2-recv/">recv</a>(2) or <a href="/docs/linux/man/2-read/">read</a>(2) and <a href="/docs/linux/man/2-send/">send</a>(2) or <a href="/docs/linux/man/2-write/">write</a>(2) system calls may be used).</p>
<p>UDP address formats are identical to those used by TCP. In particular UDP provides a port identifier in addition to the normal Internet address format. Note that the UDP port space is separate from the TCP port space (i.e., a UDP port may not be “connected” to a TCP port). In addition broadcast packets may be sent (assuming the underlying network supports this) by using a reserved “broadcast address”; this address is network interface dependent.</p>
<p>Options at the IP transport level may be used with UDP; see ip(4). UDP_ENCAP socket option may be used at the IPPROTO_UDP level to encapsulate ESP packets in UDP. Only one value is supported for this option: UDP_ENCAP_ESPINUDP from RFC 3948, defined in <code>&lt;netinet/udp.h&gt;</code>.</p> <h2>MIB VARIABLES</h2>
<p>The <code>udp</code> protocol implements a number of variables in the <code>net.inet</code> branch of the sysctl(3) MIB.</p>
<dl> 
<dt>UDPCTL_CHECKSUM</dt> 
<dd>(udp.checksum) Enable udp checksums (enabled by default).</dd> 
<dt>UDPCTL_MAXDGRAM</dt> 
<dd>(udp.maxdgram) Maximum outgoing UDP datagram size</dd> 
<dt>UDPCTL_RECVSPACE</dt> 
<dd>(udp.recvspace) Maximum space for incoming UDP datagrams</dd> 
<dt>udp.log_in_vain</dt> 
<dd>For all udp datagrams, to ports on which there is no socket listening, log the connection attempt (disabled by default).</dd> 
<dt>udp.blackhole</dt> 
<dd>When a datagram is received on a port where there is no socket listening, do not return an ICMP port unreachable message. (Disabled by default. See blackhole(4).)</dd>
</dl> <h2>ERRORS</h2>
<p>A socket operation may fail with one of the following errors returned:</p>
<dl> 
<dt>[<code>EISCONN</code>]</dt> 
<dd>when trying to establish a connection on a socket which already has one, or when trying to send a datagram with the destination address specified and the socket is already connected;</dd> 
<dt>[<code>ENOTCONN</code>]</dt> 
<dd>when trying to send a datagram, but no destination address is specified, and the socket has not been connected;</dd> 
<dt>[<code>ENOBUFS</code>]</dt> 
<dd>when the system runs out of memory for an internal data structure;</dd> 
<dt>[<code>EADDRINUSE</code>]</dt> 
<dd>when an attempt is made to create a socket with a port which has already been allocated;</dd> 
<dt>[<code>EADDRNOTAVAIL</code>]</dt> 
<dd>when an attempt is made to create a socket with a network address for which no network interface exists.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-getsockopt/">getsockopt</a>(2), <a href="/docs/linux/man/2-recv/">recv</a>(2), <a href="/docs/linux/man/2-send/">send</a>(2), <a href="/docs/linux/man/2-socket/">socket</a>(2), blackhole(4), inet(4), <a href="/docs/linux/man/4-intro/">intro</a>(4), ip(4), udplite(4)</p> <h2>HISTORY</h2>
<p>The <code>udp</code> protocol appeared in 4.2BSD.</p>

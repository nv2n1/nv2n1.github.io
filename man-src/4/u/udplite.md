---
title: "udplite(4)"
name: "udplite"
section: "4"
letter: "u"
url: "/docs/linux/man/4-udplite/"
description: "udplite – Lightweight User Datagram Protocol"
---

<p><code>udplite</code> – Lightweight User Datagram Protocol</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;sys/socket.h&gt;
#include &lt;netinet/udplite.h&gt;
int
socket(AF_INET, SOCK_DGRAM, IPPROTO_UDPLITE);</code></pre><h2>DESCRIPTION</h2>
<p>The UDP-Lite protocol provides a partial checksum which allows corrupted packets to be transmitted to the receiving application. This has advantages for some types of multimedia transport that may be able to make use of slightly damaged datagrams, rather than having them discarded by lower-layer protocols.</p>
<p>UDP-Lite supports a number of socket options which can be set with <a href="/docs/linux/man/2-setsockopt/">setsockopt</a>(2) and tested with <a href="/docs/linux/man/2-getsockopt/">getsockopt</a>(2):</p>
<dl> 
<dt><code>UDPLITE_SEND_CSCOV</code></dt> 
<dd>This option sets the sender checksum coverage. A value of zero indicates that all sent packets will have full checksum coverage. A value of 8 to 65535 limits the checksum coverage of all sent packets to the value given.</dd> 
<dt><code>UDPLITE_RECV_CSCOV</code></dt> 
<dd>This option is the receiver-side analogue. A value of zero instructs the kernel to drop all received packets not having full checksum coverage. A value of 8 to 65535 instructs the kernel to drop all received packets with a partial checksum coverage smaller than the value specified.</dd>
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
<p><a href="/docs/linux/man/2-getsockopt/">getsockopt</a>(2), <a href="/docs/linux/man/2-recv/">recv</a>(2), <a href="/docs/linux/man/2-send/">send</a>(2), <a href="/docs/linux/man/2-socket/">socket</a>(2)</p>

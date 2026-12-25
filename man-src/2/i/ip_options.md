---
title: "IP_OPTIONS(2)"
name: "ip_options"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ip_options/"
description: "ip_options – options to be sent with every packet"
---

<p>IP_OPTIONS – options to be sent with every packet</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netinet/in.h&gt;  /* Definition of IP* constants */
#include &lt;sys/socket.h&gt;
int setsockopt(int sockfd, IPPROTO_IP, IP_OPTIONS,
               const void buf[size], size_t size);
int getsockopt(int sockfd, IPPROTO_IP, IP_OPTIONS,
               void buf[size], size_t size);</code></pre><h2>DESCRIPTION</h2>
<p>Set or get the IP options to be sent with every packet from this socket.</p>
<p>The arguments are a pointer to a memory buffer containing the options and the buffer length.</p>
<p>The <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2) call sets the IP options associated with a socket. The maximum option size for IPv4 is 40 bytes. See RFC 791 for the allowed options.</p>
<p>When the initial connection request packet for a <b>SOCK_STREAM</b> socket contains IP options, the IP options will be set automatically to the options from the initial packet with routing headers reversed.</p>
<p>Incoming packets are not allowed to change options after the connection is established.</p>
<p>The processing of all incoming source routing options is disabled by default and can be enabled by using the <i>accept_source_route</i> <i>/proc</i> interface. Other options like timestamps are still handled.</p>
<p>For datagram sockets, IP options can be set only by the local user.</p>
<p>Calling <b><a href="/docs/linux/man/2-getsockopt/">getsockopt</a></b>(2) with <b>IP_OPTIONS</b> puts the current IP options used for sending into the supplied buffer.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-ipproto_ip/">IPPROTO_IP</a></b>(2const). See <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2). See <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7).</p> <h2>HISTORY</h2>
<p>Linux 2.0.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ipproto_ip/">IPPROTO_IP</a></b>(2const), <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2), <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7)</p>

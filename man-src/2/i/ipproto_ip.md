---
title: "IPPROTO_IP(2)"
name: "ipproto_ip"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ipproto_ip/"
description: "IPPROTO_IP – Linux IPv4 protocol socket options"
---

<p>IPPROTO_IP – Linux IPv4 protocol socket options</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netinet/in.h&gt;  /* Definition of IP* constants */
#include &lt;sys/socket.h&gt;
int setsockopt(int sockfd, IPPROTO_IP, int opt,
               const void val[size], size_t size);
int getsockopt(int sockfd, IPPROTO_IP, int opt,
               void val[size], size_t size);</code></pre><h2>DESCRIPTION</h2>
<p>IP supports some protocol-specific socket options that can be set with <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2) and read with <b><a href="/docs/linux/man/2-getsockopt/">getsockopt</a></b>(2). The socket option level for IP is <b>IPPROTO_IP</b>.</p>
<p>The following socket options are supported.</p>
<dl> 
<dt><b>IP_ADD_MEMBERSHIP</b>(2const)</dt> 
<dd></dd> 
<dt><b>IP_ADD_SOURCE_MEMBERSHIP</b>(2const)</dt> 
<dd></dd> 
<dt><b>IP_BIND_ADDRESS_NO_PORT</b>(2const)</dt> 
<dd></dd> 
<dt><b>IP_BLOCK_SOURCE</b>(2const)</dt> 
<dd></dd> 
<dt><b>IP_DROP_MEMBERSHIP</b>(2const)</dt> 
<dd></dd> 
<dt><b>IP_DROP_SOURCE_MEMBERSHIP</b>(2const)</dt> 
<dd></dd> 
<dt><b>IP_FREEBIND</b>(2const)</dt> 
<dd></dd> 
<dt><b>IP_HDRINCL</b>(2const)</dt> 
<dd></dd> 
<dt><b>IP_LOCAL_PORT_RANGE</b>(2const)</dt> 
<dd></dd> 
<dt><b>IP_MSFILTER</b>(2const)</dt> 
<dd></dd> 
<dt><b>IP_MTU</b>(2const)</dt> 
<dd></dd> 
<dt><b>IP_MTU_DISCOVER</b>(2const)</dt> 
<dd></dd> 
<dt><b>IP_MULTICAST_ALL</b>(2const)</dt> 
<dd></dd> 
<dt><b>IP_MULTICAST_IF</b>(2const)</dt> 
<dd></dd> 
<dt><b>IP_MULTICAST_LOOP</b>(2const)</dt> 
<dd></dd> 
<dt><b>IP_MULTICAST_TTL</b>(2const)</dt> 
<dd></dd> 
<dt><b>IP_NODEFRAG</b>(2const)</dt> 
<dd></dd> 
<dt><b>IP_OPTIONS</b>(2const)</dt> 
<dd></dd> 
<dt><b>IP_PASSSEC</b>(2const)</dt> 
<dd></dd> 
<dt><b>IP_PKTINFO</b>(2const)</dt> 
<dd></dd> 
<dt><b>IP_RECVERR</b>(2const)</dt> 
<dd></dd> 
<dt><b>IP_RECVOPTS</b>(2const)</dt> 
<dd></dd> 
<dt><b>IP_RECVORIGDSTADDR</b>(2const)</dt> 
<dd></dd> 
<dt><b>IP_RECVTOS</b>(2const)</dt> 
<dd></dd> 
<dt><b>IP_RECVTTL</b>(2const)</dt> 
<dd></dd> 
<dt><b>IP_RETOPTS</b>(2const)</dt> 
<dd></dd> 
<dt><b>IP_ROUTER_ALERT</b>(2const)</dt> 
<dd></dd> 
<dt><b>IP_TOS</b>(2const)</dt> 
<dd></dd> 
<dt><b>IP_TRANSPARENT</b>(2const)</dt> 
<dd></dd> 
<dt><b>IP_TTL</b>(2const)</dt> 
<dd></dd> 
<dt><b>IP_UNBLOCK_SOURCE</b>(2const)</dt> 
<dd></dd>
</dl> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2). See <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7).</p>
<dl> 
<dt><b>ENOPROTOOPT</b></dt> 
<dd><i>opt</i> is invalid.</dd>
</dl> <h2>HISTORY</h2>
<dl> 
<dt><b>IPPROTO_IP</b></dt> 
<dd>POSIX.1-2001.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2), <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7)</p>

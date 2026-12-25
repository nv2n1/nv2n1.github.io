---
title: "IPPROTO_IP(2)"
name: "ipproto_ip"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ipproto_ip/"
description: "ipproto_ip – Linux IPv4 protocol socket options"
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
<dt><b><a href="/docs/linux/man/2-ip_add_membership/">IP_ADD_MEMBERSHIP</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-ip_add_source_membership/">IP_ADD_SOURCE_MEMBERSHIP</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-ip_bind_address_no_port/">IP_BIND_ADDRESS_NO_PORT</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-ip_block_source/">IP_BLOCK_SOURCE</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-ip_drop_membership/">IP_DROP_MEMBERSHIP</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-ip_drop_source_membership/">IP_DROP_SOURCE_MEMBERSHIP</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-ip_freebind/">IP_FREEBIND</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-ip_hdrincl/">IP_HDRINCL</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-ip_local_port_range/">IP_LOCAL_PORT_RANGE</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-ip_msfilter/">IP_MSFILTER</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-ip_mtu/">IP_MTU</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-ip_mtu_discover/">IP_MTU_DISCOVER</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-ip_multicast_all/">IP_MULTICAST_ALL</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-ip_multicast_if/">IP_MULTICAST_IF</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-ip_multicast_loop/">IP_MULTICAST_LOOP</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-ip_multicast_ttl/">IP_MULTICAST_TTL</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-ip_nodefrag/">IP_NODEFRAG</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-ip_options/">IP_OPTIONS</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-ip_passsec/">IP_PASSSEC</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-ip_pktinfo/">IP_PKTINFO</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-ip_recverr/">IP_RECVERR</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-ip_recvopts/">IP_RECVOPTS</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-ip_recvorigdstaddr/">IP_RECVORIGDSTADDR</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-ip_recvtos/">IP_RECVTOS</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-ip_recvttl/">IP_RECVTTL</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-ip_retopts/">IP_RETOPTS</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-ip_router_alert/">IP_ROUTER_ALERT</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-ip_tos/">IP_TOS</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-ip_transparent/">IP_TRANSPARENT</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-ip_ttl/">IP_TTL</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-ip_unblock_source/">IP_UNBLOCK_SOURCE</a></b>(2const)</dt> 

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

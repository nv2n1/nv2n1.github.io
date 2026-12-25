---
title: "IPPROTO_IPV6(2)"
name: "ipproto_ipv6"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ipproto_ipv6/"
description: "ipproto_ipv6 – Linux IPv6 protocol socket options"
---

<p>IPPROTO_IPV6 – Linux IPv6 protocol socket options</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netinet/in.h&gt;  /* Definition of IP* constants */
#include &lt;sys/socket.h&gt;
int setsockopt(int sockfd, IPPROTO_IPV6, int opt,
               const void val[size], size_t size);
int getsockopt(int sockfd, IPPROTO_IPV6, int opt,
               void val[size], size_t size);</code></pre><h2>DESCRIPTION</h2>
<p>IPv6 supports some protocol-specific socket options that can be set with <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2) and read with <b><a href="/docs/linux/man/2-getsockopt/">getsockopt</a></b>(2). The socket option level for IPv6 is <b>IPPROTO_IPV6</b>. A boolean integer flag is zero when it is false, otherwise true.</p>
<p>The following socket options are supported.</p>
<dl> 
<dt><b><a href="/docs/linux/man/2-ipv6_addrform/">IPV6_ADDRFORM</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-ipv6_add_membership/">IPV6_ADD_MEMBERSHIP</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-ipv6_drop_membership/">IPV6_DROP_MEMBERSHIP</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-ipv6_mtu/">IPV6_MTU</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-ipv6_mtu_discover/">IPV6_MTU_DISCOVER</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-ipv6_multicast_hops/">IPV6_MULTICAST_HOPS</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-ipv6_multicast_if/">IPV6_MULTICAST_IF</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-ipv6_multicast_loop/">IPV6_MULTICAST_LOOP</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-ipv6_recvpktinfo/">IPV6_RECVPKTINFO</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-ipv6_rthdr/">IPV6_RTHDR</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-ipv6_authhdr/">IPV6_AUTHHDR</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-ipv6_dstopts/">IPV6_DSTOPTS</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-ipv6_hopopts/">IPV6_HOPOPTS</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-ipv6_flowinfo/">IPV6_FLOWINFO</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-ipv6_hoplimit/">IPV6_HOPLIMIT</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-ipv6_recverr/">IPV6_RECVERR</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-ipv6_router_alert/">IPV6_ROUTER_ALERT</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-ipv6_unicast_hops/">IPV6_UNICAST_HOPS</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-ipv6_v6only/">IPV6_V6ONLY</a></b>(2const)</dt> 

</dl> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2). See <b><a href="/docs/linux/man/7-ipv6/">ipv6</a></b>(7).</p>
<dl> 
<dt><b>ENOPROTOOPT</b></dt> 
<dd><i>opt</i> is invalid.</dd>
</dl> <h2>HISTORY</h2>
<dl> 
<dt><b>IPPROTO_IPV6</b></dt> 
<dd>POSIX.1-2001.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2), <b><a href="/docs/linux/man/3-cmsg/">cmsg</a></b>(3), <b><a href="/docs/linux/man/7-ipv6/">ipv6</a></b>(7)</p>

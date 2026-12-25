---
title: "IPV6_HOPLIMIT(2)"
name: "ipv6_hoplimit"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ipv6_hoplimit/"
description: "IPV6_RTHDR, IPV6_AUTHHDR, IPV6_DSTOPTS, IPV6_HOPOPTS, IPV6_FLOWINFO, IPV6_HOPLIMIT – set the delivery of control messages for incoming datagrams containing extension headers"
---

<p>IPV6_RTHDR, IPV6_AUTHHDR, IPV6_DSTOPTS, IPV6_HOPOPTS, IPV6_FLOWINFO, IPV6_HOPLIMIT – set the delivery of control messages for incoming datagrams containing extension headers</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netinet/in.h&gt;  /* Definition of IP* constants */
#include &lt;sys/socket.h&gt;
int setsockopt(int sockfd, IPPROTO_IPV6, IPV6_RTHDR,
               const int *enable, sizeof(int));
int setsockopt(int sockfd, IPPROTO_IPV6, IPV6_AUTHHDR,
               const int *enable, sizeof(int));
int setsockopt(int sockfd, IPPROTO_IPV6, IPV6_DSTOPTS,
               const int *enable, sizeof(int));
int setsockopt(int sockfd, IPPROTO_IPV6, IPV6_HOPOPTS,
               const int *enable, sizeof(int));
int setsockopt(int sockfd, IPPROTO_IPV6, IPV6_FLOWINFO,
               const int *enable, sizeof(int));
int setsockopt(int sockfd, IPPROTO_IPV6, IPV6_HOPLIMIT,
               const int *enable, sizeof(int));</code></pre><h2>DESCRIPTION</h2>
<p>Set delivery of control messages for incoming datagrams containing extension headers from the received packet.</p>
<dl> 
<dt><b>IPV6_RTHDR</b></dt> 
<dd>delivers the routing header.</dd> 
<dt><b>IPV6_AUTHHDR</b></dt> 
<dd>delivers the authentication header.</dd> 
<dt><b>IPV6_DSTOPTS</b></dt> 
<dd>delivers the destination options.</dd> 
<dt><b>IPV6_HOPOPTS</b></dt> 
<dd>delivers the hop options.</dd> 
<dt><b>IPV6_FLOWINFO</b></dt> 
<dd>delivers an integer containing the flow ID.</dd> 
<dt><b>IPV6_HOPLIMIT</b></dt> 
<dd>delivers an integer containing the hop count of the packet.</dd>
</dl>
<p>The control messages have the same type as the socket option.</p>
<p>All these header options can also be set for outgoing packets by putting the appropriate control message into the control buffer of <b><a href="/docs/linux/man/2-sendmsg/">sendmsg</a></b>(2).</p>
<p>Allowed only for <b>SOCK_DGRAM</b> or <b>SOCK_RAW</b> sockets.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-ipproto_ipv6/">IPPROTO_IPV6</a></b>(2const). See <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2). See <b><a href="/docs/linux/man/7-ipv6/">ipv6</a></b>(7).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ipproto_ipv6/">IPPROTO_IPV6</a></b>(2const), <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2), <b><a href="/docs/linux/man/3-cmsg/">cmsg</a></b>(3), <b><a href="/docs/linux/man/7-ipv6/">ipv6</a></b>(7)</p>

---
title: "IPPROTO_IPV6(2)"
name: "ipproto_ipv6"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ipproto_ipv6/"
description: "IPPROTO_IPV6 – Linux IPv6 protocol socket options"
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
<dt><b>IPV6_ADDRFORM</b>(2const)</dt> 
<dd></dd> 
<dt><b>IPV6_ADD_MEMBERSHIP</b>(2const)</dt> 
<dd></dd> 
<dt><b>IPV6_DROP_MEMBERSHIP</b>(2const)</dt> 
<dd></dd> 
<dt><b>IPV6_MTU</b>(2const)</dt> 
<dd></dd> 
<dt><b>IPV6_MTU_DISCOVER</b>(2const)</dt> 
<dd></dd> 
<dt><b>IPV6_MULTICAST_HOPS</b>(2const)</dt> 
<dd></dd> 
<dt><b>IPV6_MULTICAST_IF</b>(2const)</dt> 
<dd></dd> 
<dt><b>IPV6_MULTICAST_LOOP</b>(2const)</dt> 
<dd></dd> 
<dt><b>IPV6_RECVPKTINFO</b>(2const)</dt> 
<dd></dd> 
<dt><b>IPV6_RTHDR</b>(2const)</dt> 
<dd></dd> 
<dt><b>IPV6_AUTHHDR</b>(2const)</dt> 
<dd></dd> 
<dt><b>IPV6_DSTOPTS</b>(2const)</dt> 
<dd></dd> 
<dt><b>IPV6_HOPOPTS</b>(2const)</dt> 
<dd></dd> 
<dt><b>IPV6_FLOWINFO</b>(2const)</dt> 
<dd></dd> 
<dt><b>IPV6_HOPLIMIT</b>(2const)</dt> 
<dd></dd> 
<dt><b>IPV6_RECVERR</b>(2const)</dt> 
<dd></dd> 
<dt><b>IPV6_ROUTER_ALERT</b>(2const)</dt> 
<dd></dd> 
<dt><b>IPV6_UNICAST_HOPS</b>(2const)</dt> 
<dd></dd> 
<dt><b>IPV6_V6ONLY</b>(2const)</dt> 
<dd></dd>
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

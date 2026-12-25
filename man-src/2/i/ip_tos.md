---
title: "IP_TOS(2)"
name: "ip_tos"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ip_tos/"
description: "ip_tos – type of service"
---

<p>IP_TOS – type of service</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netinet/in.h&gt;  /* Definition of IP* constants */
#include &lt;sys/socket.h&gt;
int setsockopt(int sockfd, IPPROTO_IP, IP_TOS,
               const int *tos, sizeof(int));
int getsockopt(int sockfd, IPPROTO_IP, IP_TOS,
               int *tos, sizeof(int));</code></pre><h2>DESCRIPTION</h2>
<p>Set or receive the Type-Of-Service (TOS) field that is sent with every IP packet originating from this socket. It is used to prioritize packets on the network.</p>
<p>There are some standard TOS flags defined:</p>
<dl> 
<dt><b>IPTOS_LOWDELAY</b></dt> 
<dd>to minimize delays for interactive traffic,</dd> 
<dt><b>IPTOS_THROUGHPUT</b></dt> 
<dd>to optimize throughput,</dd> 
<dt><b>IPTOS_RELIABILITY</b></dt> 
<dd>to optimize for reliability,</dd> 
<dt><b>IPTOS_MINCOST</b></dt> 
<dd>should be used for &quot;filler data&quot; where slow transmission doesn't matter.</dd>
</dl>
<p>At most one of these TOS values can be specified. Other bits are invalid and shall be cleared.</p>
<p>Linux sends <b>IPTOS_LOWDELAY</b> datagrams first by default, but the exact behavior depends on the configured queueing discipline.</p>
<p>Some high-priority levels may require superuser privileges (the <b>CAP_NET_ADMIN</b> capability).</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-ipproto_ip/">IPPROTO_IP</a></b>(2const). See <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2). See <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7).</p> <h2>HISTORY</h2>
<p>Linux 1.0.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ipproto_ip/">IPPROTO_IP</a></b>(2const), <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2), <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7)</p>

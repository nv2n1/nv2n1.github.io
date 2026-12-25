---
title: "IP_FREEBIND(2)"
name: "ip_freebind"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ip_freebind/"
description: "ip_freebind – bind to a nonlocal or nonexistent IP address"
---

<p>IP_FREEBIND – bind to a nonlocal or nonexistent IP address</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netinet/in.h&gt;  /* Definition of IP* constants */
#include &lt;sys/socket.h&gt;
int setsockopt(int sockfd, IPPROTO_IP, IP_FREEBIND,
               const int *enable, sizeof(int));</code></pre><h2>DESCRIPTION</h2>
<p>If enabled, this boolean option allows binding to an IP address that is nonlocal or does not (yet) exist.</p>
<p>This permits listening on a socket, without requiring the underlying network interface or the specified dynamic IP address to be up at the time that the application is trying to bind to it.</p>
<p>This option is the per-socket equivalent of the <i>/proc/sys/net/ipv4/ip_nonlocal_bind</i> interface.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-ipproto_ip/">IPPROTO_IP</a></b>(2const). See <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2). See <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7).</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.4.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ipproto_ip/">IPPROTO_IP</a></b>(2const), <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2), <b><a href="/docs/linux/man/5-proc_sys_net_ipv4/">proc_sys_net_ipv4</a></b>(5), <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7)</p>

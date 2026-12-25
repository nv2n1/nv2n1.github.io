---
title: "IP_TRANSPARENT(2)"
name: "ip_transparent"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ip_transparent/"
description: "ip_transparent – transparent proxying"
---

<p>IP_TRANSPARENT – transparent proxying</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netinet/in.h&gt;  /* Definition of IP* constants */
#include &lt;sys/socket.h&gt;
int setsockopt(int sockfd, IPPROTO_IP, IP_TRANSPARENT,
               const int *enable, sizeof(int));</code></pre><h2>DESCRIPTION</h2>
<p>Setting this boolean option enables transparent proxying on this socket.</p>
<p>This socket option allows the calling application to bind to a nonlocal IP address and operate both as a client and a server with the foreign address as the local endpoint.</p>
<p>This requires that routing be set up in a way that packets going to the foreign address are routed through the TProxy box (i.e., the system hosting the application that employs the <b>IP_TRANSPARENT</b> socket option).</p>
<p>Enabling this socket option requires superuser privileges (the <b>CAP_NET_ADMIN</b> or <b>CAP_NET_RAW</b> capability).</p>
<p>TProxy redirection with the iptables TPROXY target also requires that this option be set on the redirected socket.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-ipproto_ip/">IPPROTO_IP</a></b>(2const). See <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2). See <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7).</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.6.24.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ipproto_ip/">IPPROTO_IP</a></b>(2const), <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2), <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7)</p>

---
title: "IP_MULTICAST_LOOP(2)"
name: "ip_multicast_loop"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ip_multicast_loop/"
description: "IP_MULTICAST_LOOP – loop back sent multicast packets to local sockets"
---

<p>IP_MULTICAST_LOOP – loop back sent multicast packets to local sockets</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netinet/in.h&gt;  /* Definition of IP* constants */
#include &lt;sys/socket.h&gt;
int setsockopt(int sockfd, IPPROTO_IP, IP_MULTICAST_LOOP,
               const int *enable, sizeof(int));
int getsockopt(int sockfd, IPPROTO_IP, IP_MULTICAST_LOOP,
               int *enabled, sizeof(int));</code></pre><h2>DESCRIPTION</h2>
<p>Set or read a boolean integer argument that determines whether sent multicast packets should be looped back to the local sockets.</p> <h2>ERRORS</h2>
<p>See <b>IPPROTO_IP</b>(2const). See <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2). See <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7).</p> <h2>HISTORY</h2>
<p>Linux 1.2.</p> <h2>SEE ALSO</h2>
<p><b>IPPROTO_IP</b>(2const), <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2), <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7)</p>

---
title: "IP_RECVOPTS(2)"
name: "ip_recvopts"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ip_recvopts/"
description: "ip_recvopts – receive all incoming IP options in control message"
---

<p>IP_RECVOPTS – receive all incoming IP options in control message</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netinet/in.h&gt;  /* Definition of IP* constants */
#include &lt;sys/socket.h&gt;
int setsockopt(int sockfd, IPPROTO_IP, IP_RECVOPTS,
               const int *enable, sizeof(int));</code></pre><h2>DESCRIPTION</h2>
<p>Pass all incoming IP options to the user in a <b><a href="/docs/linux/man/2-ip_options/">IP_OPTIONS</a></b>(2const) control message.</p>
<p>The routing header and other options are already filled in for the local host.</p>
<p>Not supported for <b>SOCK_STREAM</b> sockets.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-ipproto_ip/">IPPROTO_IP</a></b>(2const). See <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2). See <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7).</p> <h2>HISTORY</h2>
<p>Linux 2.2.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ipproto_ip/">IPPROTO_IP</a></b>(2const), <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2), <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7)</p>

---
title: "IP_BIND_ADDRESS_NO_PORT(2)"
name: "ip_bind_address_no_port"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ip_bind_address_no_port/"
description: "ip_bind_address_no_port – don't reserve an ephemeral port"
---

<p>IP_BIND_ADDRESS_NO_PORT – don't reserve an ephemeral port</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netinet/in.h&gt;  /* Definition of IP* constants */
#include &lt;sys/socket.h&gt;
int setsockopt(int sockfd, IPPROTO_IP, IP_BIND_ADDRESS_NO_PORT,
               const int *enable, sizeof(int));</code></pre><h2>DESCRIPTION</h2>
<p>Inform the kernel to not reserve an ephemeral port when using <b><a href="/docs/linux/man/2-bind/">bind</a></b>(2) with a port number of 0. The port will later be automatically chosen at <b><a href="/docs/linux/man/2-connect/">connect</a></b>(2) time, in a way that allows sharing a source port as long as the 4-tuple is unique.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-ipproto_ip/">IPPROTO_IP</a></b>(2const). See <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2). See <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7).</p> <h2>HISTORY</h2>
<p>Linux 4.2.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ipproto_ip/">IPPROTO_IP</a></b>(2const), <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2), <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7)</p>

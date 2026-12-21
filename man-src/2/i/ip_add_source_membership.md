---
title: "IP_ADD_SOURCE_MEMBERSHIP(2)"
name: "ip_add_source_membership"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ip_add_source_membership/"
description: "IP_ADD_SOURCE_MEMBERSHIP – join a multicast group and allow receiving data only from a specified source"
---

<p>IP_ADD_SOURCE_MEMBERSHIP – join a multicast group and allow receiving data only from a specified source</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netinet/in.h&gt;  /* Definition of IP* constants */
#include &lt;sys/socket.h&gt;
int setsockopt(int sockfd, IPPROTO_IP, IP_ADD_SOURCE_MEMBERSHIP,
               const struct ip_mreq_source *val,
               sizeof(struct ip_mreq_source));</code></pre><h2>DESCRIPTION</h2>
<p>Join a multicast group and allow receiving data only from a specified source.</p>
<p>This option can be used multiple times to allow receiving data from more than one source.</p> <h2>ERRORS</h2>
<p>See <b>IPPROTO_IP</b>(2const). See <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2). See <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7).</p> <h2>HISTORY</h2>
<p>Linux 2.4.22, Linux 2.5.68.</p> <h2>SEE ALSO</h2>
<p><b>IPPROTO_IP</b>(2const), <b>IP_ADD_MEMBERSHIP</b>(2const), <b>ip_mreq_source</b>(2type), <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2), <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7)</p>

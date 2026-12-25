---
title: "IP_BLOCK_SOURCE(2)"
name: "ip_block_source"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ip_block_source/"
description: "ip_block_source – stop receiving multicast data from a specific source in a given group"
---

<p>IP_BLOCK_SOURCE – stop receiving multicast data from a specific source in a given group</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netinet/in.h&gt;  /* Definition of IP* constants */
#include &lt;sys/socket.h&gt;
int setsockopt(int sockfd, IPPROTO_IP, IP_BLOCK_SOURCE,
               const struct ip_mreq_source *val,
               sizeof(struct ip_mreq_source));</code></pre><h2>DESCRIPTION</h2>
<p>Stop receiving multicast data from a specific source in a given group.</p>
<p>This is valid only after the application has subscribed to the multicast group using either <b><a href="/docs/linux/man/2-ip_add_membership/">IP_ADD_MEMBERSHIP</a></b>(2const) or <b><a href="/docs/linux/man/2-ip_add_source_membership/">IP_ADD_SOURCE_MEMBERSHIP</a></b>(2const).</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-ipproto_ip/">IPPROTO_IP</a></b>(2const). See <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2). See <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7).</p> <h2>HISTORY</h2>
<p>Linux 2.4.22, Linux 2.5.68.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ipproto_ip/">IPPROTO_IP</a></b>(2const), <b><a href="/docs/linux/man/2-ip_mreq_source/">ip_mreq_source</a></b>(2type), <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2), <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7)</p>

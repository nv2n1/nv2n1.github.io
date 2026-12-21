---
title: "IP_DROP_SOURCE_MEMBERSHIP(2)"
name: "ip_drop_source_membership"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ip_drop_source_membership/"
description: "IP_DROP_SOURCE_MEMBERSHIP – leave a source-specific multicast group"
---

<p>IP_DROP_SOURCE_MEMBERSHIP – leave a source-specific multicast group</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netinet/in.h&gt;  /* Definition of IP* constants */
#include &lt;sys/socket.h&gt;
int setsockopt(int sockfd, IPPROTO_IP, IP_DROP_SOURCE_MEMBERSHIP,
               const struct ip_mreq_source *val,
               sizeof(struct ip_mreq_source));</code></pre><h2>DESCRIPTION</h2>
<p>Leave a source-specific group; that is, stop receiving data from a given multicast group that comes from a given source.</p>
<p>If the application has subscribed to multiple sources within the same group, data from the remaining sources will still be delivered. To stop receiving data from all sources at once, use <b>IP_DROP_MEMBERSHIP</b>(2const).</p> <h2>ERRORS</h2>
<p>See <b>IPPROTO_IP</b>(2const). See <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2). See <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7).</p> <h2>HISTORY</h2>
<p>Linux 2.4.22, Linux 2.5.68.</p> <h2>SEE ALSO</h2>
<p><b>IPPROTO_IP</b>(2const), <b>ip_mreq_source</b>(2type), <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2), <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7)</p>

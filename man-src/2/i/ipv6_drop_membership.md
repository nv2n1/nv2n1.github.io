---
title: "IPV6_DROP_MEMBERSHIP(2)"
name: "ipv6_drop_membership"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ipv6_drop_membership/"
description: "IPV6_ADD_MEMBERSHIP, IPV6_DROP_MEMBERSHIP – join or leave a multicast group"
---

<p>IPV6_ADD_MEMBERSHIP, IPV6_DROP_MEMBERSHIP – join or leave a multicast group</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netinet/in.h&gt;  /* Definition of IP* constants */
#include &lt;sys/socket.h&gt;
int setsockopt(int sockfd, IPPROTO_IPV6, IPV6_ADD_MEMBERSHIP,
               const struct ipv6_mreq *val, sizeof(struct ipv6_mreq));
int setsockopt(int sockfd, IPPROTO_IPV6, IPV6_DROP_MEMBERSHIP,
               const struct ipv6_mreq *val, sizeof(struct ipv6_mreq));</code></pre><h2>DESCRIPTION</h2>
<p>Join or leave a multicast group.</p>
<p>See <b>IP_ADD_MULTICAST</b>(2const) and <b>IP_DROP_MULTICAST</b>(2const).</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-ipproto_ipv6/">IPPROTO_IPV6</a></b>(2const). See <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2). See <b><a href="/docs/linux/man/7-ipv6/">ipv6</a></b>(7).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ipproto_ipv6/">IPPROTO_IPV6</a></b>(2const), <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2), <b><a href="/docs/linux/man/7-ipv6/">ipv6</a></b>(7)</p>

---
title: "IP_ADD_MEMBERSHIP(2)"
name: "ip_add_membership"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ip_add_membership/"
description: "ip_add_membership – join a multicast group"
---

<p>IP_ADD_MEMBERSHIP – join a multicast group</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netinet/in.h&gt;  /* Definition of IP* constants */
#include &lt;sys/socket.h&gt;
int setsockopt(int sockfd, IPPROTO_IP, IP_ADD_MEMBERSHIP,
               const struct ip_mreqn *val, sizeof(struct ip_mreqn));</code></pre><h2>DESCRIPTION</h2>
<p>Join a multicast group.</p>
<p><b>IP_ADD_MEMBERSHIP</b> is valid only for <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2).</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-ipproto_ip/">IPPROTO_IP</a></b>(2const). See <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2). See <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7).</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>val-&gt;imr_multiaddr</i> is not a valid multicast address.</dd>
</dl> <h2>HISTORY</h2>
<p>Linux 1.2.</p>
<p>For compatibility, the old <i>ip_mreq</i> structure is still supported. The kernel determines which structure is being passed based on the size passed in the last argument.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ipproto_ip/">IPPROTO_IP</a></b>(2const), <b><a href="/docs/linux/man/2-ip_mreqn/">ip_mreqn</a></b>(2type), <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2), <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7)</p>

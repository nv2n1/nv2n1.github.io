---
title: "IP_RECVTTL(2)"
name: "ip_recvttl"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ip_recvttl/"
description: "ip_recvttl – enable IP_TTL control message"
---

<p>IP_RECVTTL – enable IP_TTL control message</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netinet/in.h&gt;  /* Definition of IP* constants */
#include &lt;sys/socket.h&gt;
int setsockopt(int sockfd, IPPROTO_IP, int opt,
               const int *enable, sizeof(int));</code></pre><h2>DESCRIPTION</h2>
<p>When this flag is set, pass a <b><a href="/docs/linux/man/2-ip_ttl/">IP_TTL</a></b>(2const) control message with the time-to-live field of the received packet as a 32 bit integer.</p>
<p>Not supported for <b>SOCK_STREAM</b> sockets.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-ipproto_ip/">IPPROTO_IP</a></b>(2const). See <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2). See <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7).</p> <h2>VERSIONS</h2>
<p>Some BSD sockets implementations also provide an <b>IP_RECVTTL</b> option, but an ancillary message with type <b>IP_RECVTTL</b> is passed with the incoming packet. This is different from the <b><a href="/docs/linux/man/2-ip_ttl/">IP_TTL</a></b>(2const) option used in Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.2.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ipproto_ip/">IPPROTO_IP</a></b>(2const), <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2), <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7)</p>

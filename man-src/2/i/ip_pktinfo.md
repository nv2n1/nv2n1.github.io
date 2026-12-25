---
title: "IP_PKTINFO(2)"
name: "ip_pktinfo"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ip_pktinfo/"
description: "ip_pktinfo – information about the incoming packet"
---

<p>IP_PKTINFO – information about the incoming packet</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netinet/in.h&gt;  /* Definition of IP* constants */
#include &lt;sys/socket.h&gt;
int setsockopt(int sockfd, IPPROTO_IP, IP_PKTINFO,
               const int *enable, sizeof(int));</code></pre><h2>DESCRIPTION</h2>
<p>Pass an <b>IP_PKTINFO</b> ancillary message that contains a <b><a href="/docs/linux/man/2-in_pktinfo/">in_pktinfo</a></b>(2type) structure that supplies some information about the incoming packet. This works only for datagram oriented sockets.</p>
<p>The argument is a flag that tells the socket whether the <b>IP_PKTINFO</b> message should be passed or not.</p>
<p>The message itself can be sent/retrieved only as a control message with a packet using <b><a href="/docs/linux/man/2-recvmsg/">recvmsg</a></b>(2) or <b><a href="/docs/linux/man/2-sendmsg/">sendmsg</a></b>(2).</p>
<p>Not supported for <b>SOCK_STREAM</b> sockets.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-ipproto_ip/">IPPROTO_IP</a></b>(2const). See <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2). See <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7).</p> <h2>VERSIONS</h2>
<p>Some BSD sockets implementations provide <b>IP_RCVDSTADDR</b> and <b>IP_RECVIF</b> socket options to get the destination address and the interface of received datagrams. Linux has the more general <b>IP_PKTINFO</b> for the same task.</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.2.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-in_pktinfo/">in_pktinfo</a></b>(2const), <b><a href="/docs/linux/man/2-ipproto_ip/">IPPROTO_IP</a></b>(2const), <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2), <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7)</p>

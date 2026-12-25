---
title: "IP_PASSSEC(2)"
name: "ip_passsec"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ip_passsec/"
description: "ip_passsec – receive the security context of the peer socket"
---

<p>IP_PASSSEC – receive the security context of the peer socket</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netinet/in.h&gt;  /* Definition of IP* constants */
#include &lt;sys/socket.h&gt;
int setsockopt(int sockfd, IPPROTO_IP, IP_PASSSEC,
               const int *enable, sizeof(int));
int getsockopt(int sockfd, IPPROTO_IP, IP_PASSSEC,
               int *enabled, sizeof(int));</code></pre><h2>DESCRIPTION</h2>
<p>If labeled IPSEC or NetLabel is configured on the sending and receiving hosts, this option enables receiving of the security context of the peer socket in an ancillary message of type <b>SCM_SECURITY</b> retrieved using <b><a href="/docs/linux/man/2-recvmsg/">recvmsg</a></b>(2).</p>
<p>This option is supported only for UDP sockets; for TCP or SCTP sockets, see <b><a href="/docs/linux/man/2-so_peersec/">SO_PEERSEC</a></b>(2const).</p>
<p>The security context returned in the <b>SCM_SECURITY</b> ancillary message is of the same format as the one described in <b><a href="/docs/linux/man/2-so_peersec/">SO_PEERSEC</a></b>(2const).</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-ipproto_ip/">IPPROTO_IP</a></b>(2const). See <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2). See <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7).</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.6.17.</p> <h2>CAVEATS</h2>
<p>The reuse of the <b>SCM_SECURITY</b> message type for the <b>IP_PASSSEC</b> socket option was likely a mistake, since other IP control messages use their own numbering scheme in the IP namespace and often use the socket option value as the message type. There is no conflict currently since the IP option with the same value as <b>SCM_SECURITY</b> is <b><a href="/docs/linux/man/2-ip_hdrincl/">IP_HDRINCL</a></b>(2const) and this is never used for a control message type.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ipproto_ip/">IPPROTO_IP</a></b>(2const), <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2), <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7)</p>

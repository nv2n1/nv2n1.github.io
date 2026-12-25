---
title: "IP_MTU_DISCOVER(2)"
name: "ip_mtu_discover"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ip_mtu_discover/"
description: "ip_mtu_discover – path maximum transfer unit size discovery"
---

<p>IP_MTU_DISCOVER – path maximum transfer unit size discovery</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netinet/in.h&gt;  /* Definition of IP* constants */
#include &lt;sys/socket.h&gt;
int setsockopt(int sockfd, IPPROTO_IP, IP_MTU_DISCOVER,
               const int *val, sizeof(int));
int getsockopt(int sockfd, IPPROTO_IP, IP_MTU_DISCOVER,
               int *val, sizeof(int));</code></pre><h2>DESCRIPTION</h2>
<p>Set or receive the Path MTU Discovery setting for a socket.</p>
<p>When enabled, Linux will perform Path MTU Discovery as defined in RFC 1191 on <b>SOCK_STREAM</b> sockets.</p>
<p>For non-<b>SOCK_STREAM</b> sockets, <b>IP_PMTUDISC_DO</b> forces the don't-fragment flag to be set on all outgoing packets. It is the user's responsibility to packetize the data in MTU-sized chunks and to do the retransmits if necessary. The kernel will reject (with <b>EMSGSIZE</b>) datagrams that are bigger than the known path MTU. <b>IP_PMTUDISC_WANT</b> will fragment a datagram if needed according to the path MTU, or will set the don't-fragment flag otherwise.</p>
<p>The system-wide default can be toggled between <b>IP_PMTUDISC_WANT</b> and <b>IP_PMTUDISC_DONT</b> by writing (respectively, zero and nonzero values) to the <i>/proc/sys/net/ipv4/ip_no_pmtu_disc</i> file.</p>
<table> <tr> <td style="text-align: center;">Path MTU discovery value</td> <td>Meaning</td> </tr> <tr> <td>IP_PMTUDISC_WANT</td> <td>Use per-route settings.</td> </tr> <tr> <td>IP_PMTUDISC_DONT</td> <td>Never do Path MTU Discovery.</td> </tr> <tr> <td>IP_PMTUDISC_DO</td> <td>Always do Path MTU Discovery.</td> </tr> <tr> <td>IP_PMTUDISC_PROBE</td> <td>Set DF but ignore Path MTU.</td> </tr>
</table>
<p>When PMTU discovery is enabled, the kernel automatically keeps track of the path MTU per destination host. When it is connected to a specific peer with <b><a href="/docs/linux/man/2-connect/">connect</a></b>(2), the currently known path MTU can be retrieved conveniently using the <b><a href="/docs/linux/man/2-ip_mtu/">IP_MTU</a></b>(2const) socket option (e.g., after an <b>EMSGSIZE</b> error occurred). The path MTU may change over time. For connectionless sockets with many destinations, the new MTU for a given destination can also be accessed using the error queue (see <b><a href="/docs/linux/man/2-ip_recverr/">IP_RECVERR</a></b>(2const)). A new error will be queued for every incoming MTU update.</p>
<p>While MTU discovery is in progress, initial packets from datagram sockets may be dropped. Applications using UDP should be aware of this and not take it into account for their packet retransmit strategy.</p>
<p>To bootstrap the path MTU discovery process on unconnected sockets, it is possible to start with a big datagram size (headers up to 64 kilobytes long) and let it shrink by updates of the path MTU.</p>
<p>To get an initial estimate of the path MTU, connect a datagram socket to the destination address using <b><a href="/docs/linux/man/2-connect/">connect</a></b>(2) and retrieve the MTU by calling <b><a href="/docs/linux/man/2-getsockopt/">getsockopt</a></b>(2) with the <b><a href="/docs/linux/man/2-ip_mtu/">IP_MTU</a></b>(2const) option.</p>
<p>It is possible to implement RFC 4821 MTU probing with <b>SOCK_DGRAM</b> or <b>SOCK_RAW</b> sockets by setting a value of <b>IP_PMTUDISC_PROBE</b>. This is also particularly useful for diagnostic tools such as <b><a href="/docs/linux/man/8-tracepath/">tracepath</a></b>(8) that wish to deliberately send probe packets larger than the observed Path MTU.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-ipproto_ip/">IPPROTO_IP</a></b>(2const). See <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2). See <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7).</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.2.</p>
<dl> 
<dt><b>IP_PMTUDISC_PROBE</b></dt> 
<dd>Linux 2.6.22.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ipproto_ip/">IPPROTO_IP</a></b>(2const), <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2), <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7)</p>

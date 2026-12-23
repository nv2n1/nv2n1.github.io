---
title: "in_pktinfo(2)"
name: "in_pktinfo"
section: "2"
letter: "i"
url: "/docs/linux/man/2-in_pktinfo/"
description: "in_pktinfo – information about the incoming packet"
---

<p>in_pktinfo – information about the incoming packet</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netinet/in.h&gt;
struct in_pktinfo {
    unsigned int    ipi_ifindex;   /* Interface index */
    struct in_addr  ipi_spec_dst;  /* Local address */
    struct in_addr  ipi_addr;      /* Header Destination address */
};</code></pre><h2>DESCRIPTION</h2> <h3>recvmsg(2)</h3>
<p>When returned by <b><a href="/docs/linux/man/2-recvmsg/">recvmsg</a></b>(2)<b>,</b> <i>.ipi_ifindex</i> is the unique index of the interface the packet was received on.</p>
<p><i>.ipi_spec_dst</i> is the preferred source address for replies to the given packet.</p>
<p><i>.ipi_addr</i> is the destination address in the packet header.</p>
<p>These addresses are usually the same, but can differ for broadcast or multicast packets. Depending on the configured routes, <i>.ipi_spec_dst</i> might belong to a different interface from the one that received the packet.</p> <h3>sendmsg(2)</h3>
<p>If <b>IP_PKTINFO</b> is passed to <b><a href="/docs/linux/man/2-sendmsg/">sendmsg</a></b>(2) and <i>.ipi_spec_dst</i> is not zero, then it is used as the local source address, for the routing table lookup, and for setting up IP source route options.</p>
<p>When <i>.ipi_ifindex</i> is not zero, the primary local address of the interface specified by the index overwrites <i>.ipi_spec_dst</i> for the routing table lookup.</p>
<p><i>.ipi_addr</i> is ignored.</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.2.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ip_pktinfo/">IP_PKTINFO</a></b>(2const), <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2), <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7)</p>

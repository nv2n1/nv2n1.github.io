---
title: "ip_mreq_source(2)"
name: "ip_mreq_source"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ip_mreq_source/"
description: "ip_mreq_source – IP multicast request source"
---

<p>ip_mreq_source – IP multicast request source</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netinet/in.h&gt;
struct ip_mreq_source {
    struct in_addr  imr_multiaddr;   /* IP multicast group address */
    struct in_addr  imr_interface;   /* IP address of local interface */
    struct in_addr  imr_sourceaddr;  /* IP address of multicast source */
};</code></pre><h2>DESCRIPTION</h2>
<p>The <i>ip_mreq_source</i> structure is similar to the <b><a href="/docs/linux/man/2-ip_mreqn/">ip_mreqn</a></b>(2type) structure.</p>
<dl> 
<dt><i>.imr_multiaddr</i></dt> 
<dd>The address of the multicast group the application wants to join or leave.</dd> 
<dt><i>.imr_interface</i></dt> 
<dd>The address of the local interface with which the system should join or leave the multicast group.</dd> 
<dt><i>.imr_sourceaddr</i></dt> 
<dd>The address of the source the application wants to receive data from.</dd>
</dl> <h2>HISTORY</h2>
<p>Linux 2.4.22, Linux 2.5.68.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ip_add_source_membership/">IP_ADD_SOURCE_MEMBERSHIP</a></b>(2const), <b><a href="/docs/linux/man/2-ip_block_source/">IP_BLOCK_SOURCE</a></b>(2const), <b><a href="/docs/linux/man/2-ip_drop_source_membership/">IP_DROP_SOURCE_MEMBERSHIP</a></b>(2const), <b><a href="/docs/linux/man/2-ip_unblock_source/">IP_UNBLOCK_SOURCE</a></b>(2const), <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7).</p>

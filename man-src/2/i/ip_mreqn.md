---
title: "ip_mreqn(2)"
name: "ip_mreqn"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ip_mreqn/"
description: "ip_mreqn, ip_mreq – IP multicast request index"
---

<p>ip_mreqn, ip_mreq – IP multicast request index</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netinet/in.h&gt;  /* Definition of IP* constants */
struct ip_mreqn {
    struct in_addr  imr_multiaddr;  /* IP multicast group address */
    struct in_addr  imr_address;    /* IP address of local interface */
    int             imr_ifindex;    /* interface index */
};
struct ip_mreq {
    struct in_addr  imr_multiaddr;  /* IP multicast group address */
    struct in_addr  imr_address;    /* IP address of local interface */
};</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><i>.imr_multiaddr</i></dt> 
<dd>The address of the multicast group the application wants to join or leave. It must be a valid multicast address.</dd> 
<dt><i>.imr_address</i></dt> 
<dd>The address of the local interface with which the system should join the multicast group; if it is equal to <b>INADDR_ANY</b>, an appropriate interface is chosen by the system.</dd> 
<dt><i>.imr_ifindex</i></dt> 
<dd>The interface index of the interface that should join/leave the <i>.imr_multiaddr</i> group, or 0 to indicate any interface.</dd>
</dl> <h2>HISTORY</h2>
<dl> 
<dt><i>ip_mreqn</i></dt> 
<dd>Linux 2.2.</dd> 
<dt><i>ip_mreq</i></dt> 
<dd>Linux 1.2.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ip_add_membership/">IP_ADD_MEMBERSHIP</a></b>(2const), <b><a href="/docs/linux/man/2-ip_drop_membership/">IP_DROP_MEMBERSHIP</a></b>(2const), <b><a href="/docs/linux/man/2-ip_multicast_if/">IP_MULTICAST_IF</a></b>(2const), <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7)</p>

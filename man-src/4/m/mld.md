---
title: "mld(4)"
name: "mld"
section: "4"
letter: "m"
url: "/docs/linux/man/4-mld/"
description: "mld – Multicast Listener Discovery Protocol"
---

<p><code>mld</code> – Multicast Listener Discovery Protocol</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;sys/socket.h&gt;
#include &lt;netinet/in.h&gt;
#include &lt;netinet/in_systm.h&gt;
#include &lt;netinet/ip6.h&gt;
#include &lt;netinet/icmp6.h&gt;
#include &lt;netinet6/mld6.h&gt;
int
socket(AF_INET6, SOCK_RAW, IPPROTO_ICMPV6);</code></pre><h2>DESCRIPTION</h2>
<p>MLD is a control plane protocol used by IPv6 hosts and routers to propagate multicast group membership information. Normally this protocol is not used directly, except by the kernel itself, in response to multicast membership requests by user applications. Multicast routing protocol daemons may open a raw socket to directly interact with <code>mld</code> and receive membership reports.</p>
<p>As of FreeBSD 8.0, MLD version 2 is implemented. This adds support for Source-Specific Multicast (SSM), whereby applications may communicate to upstream multicast routers that they are only interested in receiving multicast streams from particular sources. The retransmission of state-change reports adds some robustness to the protocol.</p> <h2>SYSCTL VARIABLES</h2>
<dl> 
<dt>net.inet6.mld.ifinfo</dt> 
<dd>This opaque read-only variable exposes the per-link MLDv2 status to ifmcstat(8).</dd> 
<dt>net.inet6.mld.gsrdelay</dt> 
<dd>This variable specifies the time threshold, in seconds, for processing Group-and-Source Specific Queries (GSR). As GSR query processing requires maintaining state on the host, it may cause memory to be allocated, and is therefore a potential attack point for Denial-of-Service (DoS). If more than one GSR query is received within this threshold, it will be dropped, to mitigate the potential for DoS.</dd> 
<dt>net.inet6.mld.v1enable</dt> 
<dd>If this variable is non-zero, then MLDv1 membership queries (and host reports) will be processed by this host, and backwards compatibility will be enabled until the v1 'Older Version Querier Present' timer expires. This sysctl is normally enabled by default.</dd>
</dl> <h2>SEE ALSO</h2>
<p>netstat(1), sourcefilter(3), icmp6(4), inet(4), multicast(4), ifmcstat(8)</p> <h2>HISTORY</h2>
<p>The <code>mld</code> manual page appeared in FreeBSD 8.0.</p>

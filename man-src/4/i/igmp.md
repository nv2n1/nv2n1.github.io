---
title: "igmp(4)"
name: "igmp"
section: "4"
letter: "i"
url: "/docs/linux/man/4-igmp/"
description: "igmp – Internet Group Management Protocol"
---

<p><code>igmp</code> – Internet Group Management Protocol</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;sys/socket.h&gt;
#include &lt;netinet/in.h&gt;
#include &lt;netinet/in_systm.h&gt;
#include &lt;netinet/ip.h&gt;
#include &lt;netinet/igmp.h&gt;
int
socket(AF_INET, SOCK_RAW, IPPROTO_IGMP);</code></pre><h2>DESCRIPTION</h2>
<p>IGMP is a control plane protocol used by IPv4 hosts and routers to propagate multicast group membership information. Normally this protocol is not used directly, except by the kernel itself, in response to multicast membership requests by user applications. Routing protocols may open a raw socket to directly interact with <code>igmp</code>.</p>
<p>As of FreeBSD 8.0, IGMP version 3 is implemented. This adds support for Source-Specific Multicast (SSM), whereby applications may communicate to upstream multicast routers that they are only interested in receiving multicast streams from particular sources.</p> <h2>SYSCTL VARIABLES</h2>
<dl> 
<dt>net.inet.igmp.stats</dt> 
<dd>This opaque read-only variable exposes the stack-wide IGMPv3 protocol statistics to netstat(1).</dd> 
<dt>net.inet.igmp.ifinfo</dt> 
<dd>This opaque read-only variable exposes the per-link IGMPv3 status to ifmcstat(8).</dd> 
<dt>net.inet.igmp.gsrdelay</dt> 
<dd>This variable specifies the time threshold, in seconds, for processing Group-and-Source Specific Queries (GSR). As GSR query processing requires maintaining state on the host, it may cause memory to be allocated, and is therefore a potential attack point for Denial-of-Service (DoS). If more than one GSR query is received within this threshold, it will be dropped, to mitigate the potential for DoS.</dd> 
<dt>net.inet.igmp.default_version</dt> 
<dd>This variable controls the default version of IGMP to be used on all links. This sysctl is normally set to 3 by default.</dd> 
<dt>net.inet.igmp.legacysupp</dt> 
<dd>If this variable is non-zero, then IGMP v1 and v2 membership reports received on a link will be allowed to suppress the IGMP v3 state-change reports which would otherwise be issued by this host. This sysctl is normally enabled by default.</dd> 
<dt>net.inet.igmp.v2enable</dt> 
<dd>If this variable is non-zero, then IGMP v2 membership queries will be processed by this host, and backwards compatibility will be enabled until the v2 'Old Querier Present' timer expires. This sysctl is normally enabled by default.</dd> 
<dt>net.inet.igmp.v1enable</dt> 
<dd>If this variable is non-zero, then IGMP v1 membership queries will be processed by this host, and backwards compatibility will be enabled until the v1 'Old Querier Present' timer expires. This sysctl is normally enabled by default.</dd> 
<dt>net.inet.igmp.sendlocal</dt> 
<dd>If this variable is non-zero, then IGMP state-changes for groups in the 224.0.0.0/24 link-scope prefix will be issued. This behaviour is recommended if deploying FreeBSD in a network environment with layer 2 devices which snoop IGMP traffic to mitigate multicast propagation throughout the network. This sysctl is normally enabled by default.</dd> 
<dt>net.inet.igmp.sendra</dt> 
<dd>If this variable is non-zero, then IGMP v2 and v3 reports will contain the IP Router Alert option. This sysctl is normally enabled by default.</dd> 
<dt>net.inet.igmp.recvifkludge</dt> 
<dd>If this variable is non-zero, then received IGMP reports which contain 0.0.0.0 as their source will be rewritten to contain the subnet address. This is useful when there are hosts on-link which have not yet been configured with a primary IPv4 address. This sysctl is normally enabled by default.</dd>
</dl> <h2>SEE ALSO</h2>
<p>netstat(1), sourcefilter(3), inet(4), multicast(4), ifmcstat(8)</p> <h2>HISTORY</h2>
<p>The <code>igmp</code> manual page re-appeared in FreeBSD 8.0.</p>

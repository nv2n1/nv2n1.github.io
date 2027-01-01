---
title: "inet(4)"
name: "inet"
section: "4"
letter: "i"
url: "/docs/linux/man/4-inet/"
description: "inet – Internet protocol family"
---

<p><code>inet</code> – Internet protocol family</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;netinet/in.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The Internet protocol family is a collection of protocols layered atop the <i>Internet Protocol</i> (IP) transport layer, and utilizing the Internet address format. The Internet family provides protocol support for the <code>SOCK_STREAM</code>, <code>SOCK_DGRAM</code>, and <code>SOCK_RAW</code> socket types; the <code>SOCK_RAW</code> interface provides access to the IP protocol.</p> <h2>ADDRESSING</h2>
<p>Internet addresses are four byte quantities, stored in network standard format (on little endian machines, such as the alpha, amd64 and i386 these are word and byte reversed). The include file <code>&lt;netinet/in.h&gt;</code> defines this address as a discriminated union.</p>
<p>Sockets bound to the Internet protocol family utilize the following addressing structure,</p> <pre>struct sockaddr_in {
	uint8_t		sin_len;
	sa_family_t	sin_family;
	in_port_t	sin_port;
	struct in_addr	sin_addr;
	char		sin_zero[8];
};</pre> <p>Sockets may be created with the local address <code>INADDR_ANY</code> to affect “wildcard” matching on incoming messages. The address in a <a href="/docs/linux/man/2-connect/">connect</a>(2) or <a href="/docs/linux/man/2-sendto/">sendto</a>(2) call may be given as <code>INADDR_ANY</code> to mean “this host”. The distinguished address <code>INADDR_BROADCAST</code> is allowed as a shorthand for the broadcast address on the primary network if the first network configured supports broadcast.</p> <h2>PROTOCOLS</h2>
<p>The Internet protocol family is comprised of the IP network protocol, Internet Control Message Protocol (ICMP), Internet Group Management Protocol (IGMP), Transmission Control Protocol (TCP), and User Datagram Protocol (UDP). TCP is used to support the <code>SOCK_STREAM</code> abstraction while UDP is used to support the <code>SOCK_DGRAM</code> abstraction. A raw interface to IP is available by creating an Internet socket of type <code>SOCK_RAW</code>. The ICMP message protocol is accessible from a raw socket.</p>
<p>The <code>inet</code> address on an interface consist of the address itself, the netmask, either broadcast address in case of a broadcast interface or peers address in case of point-to-point interface. The following <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) commands are provided for a datagram socket in the Internet domain:</p>
 <dl> 
<dt><code>SIOCAIFADDR</code></dt> 
<dd>Add address to an interface. The command requires <var>struct in_aliasreq</var> as argument.</dd> 
<dt><code>SIOCDIFADDR</code></dt> 
<dd>Delete address from an interface. The command requires <var>struct ifreq</var> as argument.</dd> 
<dt><code>SIOCGIFADDR</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>SIOCGIFBRDADDR</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>SIOCGIFDSTADDR</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>SIOCGIFNETMASK</code></dt> 
<dd>Return address information from interface. The returned value is in <var>struct ifreq</var>. This way of address information retrieval is obsoleted, a preferred way is to use <a href="/docs/linux/man/3-getifaddrs/">getifaddrs</a>(3) API.</dd>
</dl> <h3>MIB Variables</h3>
<p>A number of variables are implemented in the net.inet branch of the sysctl(3) MIB. In addition to the variables supported by the transport protocols (for which the respective manual pages may be consulted), the following general variables are defined:</p>
<dl> 
<dt><code>IPCTL_FORWARDING</code></dt> 
<dd>(ip.forwarding) Boolean: enable/disable forwarding of IP packets. Defaults to off.</dd> 
<dt><code>IPCTL_SENDREDIRECTS</code></dt> 
<dd>(ip.redirect) Boolean: enable/disable sending of ICMP redirects in response to IP packets for which a better, and for the sender directly reachable, route and next hop is known. Defaults to on.</dd> 
<dt><code>IPCTL_DEFTTL</code></dt> 
<dd>(ip.ttl) Integer: default time-to-live (“TTL”) to use for outgoing IP packets.</dd> 
<dt><code>IPCTL_ACCEPTSOURCEROUTE</code></dt> 
<dd>(ip.accept_sourceroute) Boolean: enable/disable accepting of source-routed IP packets (default false).</dd> 
<dt><code>IPCTL_SOURCEROUTE</code></dt> 
<dd>(ip.sourceroute) Boolean: enable/disable forwarding of source-routed IP packets (default false).</dd> 
<dt><var>ip.process_options</var></dt> 
<dd>Integer: control IP options processing. By setting this variable to 0, all IP options in the incoming packets will be ignored, and the packets will be passed unmodified. By setting to 1, IP options in the incoming packets will be processed accordingly. By setting to 2, an ICMP “prohibited by filter” message will be sent back in response to incoming packets with IP options. Default is 1. This <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variable affects packets destined for a local host as well as packets forwarded to some other host.</dd> 
<dt><var>ip.rfc6864</var></dt> 
<dd>Boolean: control IP IDs generation behaviour. True value enables RFC6864 support, which specifies that IP ID field of <i>atomic</i> datagrams can be set to any value. The FreeBSD implementation sets it to zero. Enabled by default.</dd> 
<dt><var>ip.random_id</var></dt> 
<dd>Boolean: control IP IDs generation behaviour. Setting this <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) to 1 causes the ID field in <i>non-atomic</i> IP datagrams (or all IP datagrams, if <var>ip.rfc6864</var> is disabled) to be randomized instead of incremented by 1 with each packet generated. This closes a minor information leak which allows remote observers to determine the rate of packet generation on the machine by watching the counter. At the same time, on high-speed links, it can decrease the ID reuse cycle greatly. Default is 0 (sequential IP IDs). IPv6 flow IDs and fragment IDs are always random.</dd> 
<dt><var>ip.maxfrags</var></dt> 
<dd>Integer: maximum number of fragments the host will accept and simultaneously hold across all reassembly queues in all VNETs. If set to 0, reassembly is disabled. If set to -1, this limit is not applied. This limit is recalculated when the number of mbuf clusters is changed. This is a global limit.</dd> 
<dt><var>ip.maxfragpackets</var></dt> 
<dd>Integer: maximum number of fragmented packets the host will accept and simultaneously hold in the reassembly queue for a particular VNET. 0 means that the host will not accept any fragmented packets for that VNET. -1 means that the host will not apply this limit for that VNET. This limit is recalculated when the number of mbuf clusters is changed. This is a per-VNET limit.</dd> 
<dt><var>ip.maxfragbucketsize</var></dt> 
<dd>Integer: maximum number of reassembly queues per bucket. Fragmented packets are hashed to buckets. Each bucket has a list of reassembly queues. The system must compare the incoming packets to the existing reassembly queues in the bucket to find a matching reassembly queue. To preserve system resources, the system limits the number of reassembly queues allowed in each bucket. This limit is recalculated when the number of mbuf clusters is changed or when the value of <var>ip.maxfragpackets</var> changes. This is a per-VNET limit.</dd> 
<dt><var>ip.maxfragsperpacket</var></dt> 
<dd>Integer: maximum number of fragments the host will accept and hold in the reassembly queue for a packet. 0 means that the host will not accept any fragmented packets for the VNET. This is a per-VNET limit.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-ioctl/">ioctl</a>(2), <a href="/docs/linux/man/2-socket/">socket</a>(2), <a href="/docs/linux/man/3-getifaddrs/">getifaddrs</a>(3), sysctl(3), icmp(4), <a href="/docs/linux/man/4-intro/">intro</a>(4), ip(4), ipfirewall(4), route(4), tcp(4), udp(4), pfil(9)</p>
<p><cite>An Introductory 4.3 BSD Interprocess Communication Tutorial, <i>PS1</i>, 7.</cite></p>
<p><cite>An Advanced 4.3 BSD Interprocess Communication Tutorial, <i>PS1</i>, 8.</cite></p> <h2>HISTORY</h2>
<p>The <code>inet</code> protocol interface appeared in 4.2BSD. The “protocol cloning” code appeared in FreeBSD 2.1.</p> <h2>CAVEATS</h2>
<p>The Internet protocol support is subject to change as the Internet protocols develop. Users should not depend on details of the current implementation, but rather the services exported.</p>

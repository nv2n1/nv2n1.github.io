---
title: "dtrace_ip(4)"
name: "dtrace_ip"
section: "4"
letter: "d"
url: "/docs/linux/man/4-dtrace_ip/"
description: "dtrace_ip – a DTrace provider for tracing events related to the IPv4 and IPv6 protocols"
---

<p><code>dtrace_ip</code> – a DTrace provider for tracing events related to the IPv4 and IPv6 protocols</p> <h2>SYNOPSIS</h2>
<pre><code>ip:::receive(pktinfo_t *, csinfo_t *, ipinfo_t *, ifinfo_t *, ipv4info_t *, ipv6info_t *);
ip:::send(pktinfo_t *, csinfo_t *, ipinfo_t *, ifinfo_t *, ipv4info_t *, ipv6info_t *);</code></pre><h2>DESCRIPTION</h2>
<p>The DTrace <code>ip</code> provider allows users to trace events in the ip(4) and ip6(4) protocol implementations. The <code>ip:::send</code>() probe fires whenever the kernel prepares to transmit an IP packet, and the <code>ip:::receive</code>() probe fires whenever the kernel receives an IP packet. The arguments to these probes can be used to obtain detailed information about the IP headers of the corresponding packet, as well as the network interface on which the packet was sent or received. Unlike the dtrace_tcp(4) and dtrace_udp(4) providers, <code>ip</code> provider probes are triggered by forwarded packets. That is, the probes will fire on packets that are not destined to the local host.</p> <h2>ARGUMENTS</h2>
<p>The <var>pktinfo_t</var> argument is currently unimplemented and is included for compatibility with other implementations of this provider. Its fields are:</p> <dl> 
<dt><var>uintptr_t pkt_addr</var></dt> 
<dd>Always set to 0.</dd>
</dl> <p>The <var>csinfo_t</var> argument is currently unimplemented and is included for compatibility with other implementations of this provider. Its fields are:</p> <dl> 
<dt><var>uintptr_t cs_addr</var></dt> 
<dd>Always set to 0.</dd> 
<dt><var>uint64_t cs_cid</var></dt> 
<dd>A pointer to the <var>struct inpcb</var> for this packet, or <code>NULL</code>.</dd> 
<dt><var>pid_t cs_pid</var></dt> 
<dd>Always set to 0.</dd>
</dl> <p>The <var>ipinfo_t</var> argument contains IP fields common to both IPv4 and IPv6 packets. Its fields are:</p> <dl> 
<dt><var>uint8_t ip_ver</var></dt> 
<dd>IP version of the packet, 4 for IPv4 packets and 6 for IPv6 packets.</dd> 
<dt><var>uint32_t ip_plength</var></dt> 
<dd>IP payload size. This does not include the size of the IP header or IPv6 option headers.</dd> 
<dt><var>string ip_saddr</var></dt> 
<dd>IP source address.</dd> 
<dt><var>string ip_daddr</var></dt> 
<dd>IP destination address.</dd>
</dl> <p>The <var>ifinfo_t</var> argument describes the outgoing and incoming interfaces for the packet in the <code>ip:::send</code>() and <code>ip:::receive</code>() probes respectively. Its fields are:</p> <dl> 
<dt><var>string if_name</var></dt> 
<dd>The interface name.</dd> 
<dt><var>int8_t if_local</var></dt> 
<dd>A boolean value indicating whether or not the interface is a loopback interface.</dd> 
<dt><var>uintptr_t if_addr</var></dt> 
<dd>A pointer to the <var>struct ifnet</var> which describes the interface. See the ifnet(9) manual page.</dd>
</dl> <p>The <var>ipv4info_t</var> argument contains the fields of the IP header for IPv4 packets. This argument is <code>NULL</code> for IPv6 packets. DTrace scripts should use the <code>ip_ver</code>() field in the <var>ipinfo_t</var> argument to determine whether to use this argument. Its fields are:</p> <dl> 
<dt><var>uint8_t ipv4_ver</var></dt> 
<dd>IP version. This will always be 4 for IPv4 packets.</dd> 
<dt><var>uint8_t ipv4_ihl</var></dt> 
<dd>The IP header length, including options, in 32-bit words.</dd> 
<dt><var>uint8_t ipv4_tos</var></dt> 
<dd>IP type of service field.</dd> 
<dt><var>uint16_t ipv4_length</var></dt> 
<dd>The total packet length, including the header, in bytes.</dd> 
<dt><var>uint16_t ipv4_ident</var></dt> 
<dd>Identification field.</dd> 
<dt><var>uint8_t ipv4_flags</var></dt> 
<dd>The IP flags.</dd> 
<dt><var>uint16_t ipv4_offset</var></dt> 
<dd>The fragment offset of the packet.</dd> 
<dt><var>uint8_t ipv4_ttl</var></dt> 
<dd>Time to live field.</dd> 
<dt><var>uint8_t ipv4_protocol</var></dt> 
<dd>Next-level protocol ID.</dd> 
<dt><var>string ipv4_protostr</var></dt> 
<dd>A string containing the name of the encapsulated protocol. The protocol strings are defined in the <var>protocol</var> array in /usr/lib/dtrace/ip.d</dd> 
<dt><var>uint16_t ipv4_checksum</var></dt> 
<dd>The IP checksum.</dd> 
<dt><var>ipaddr_t ipv4_src</var></dt> 
<dd>IPv4 source address.</dd> 
<dt><var>ipaddr_t ipv4_dst</var></dt> 
<dd>IPv4 destination address.</dd> 
<dt><var>string ipv4_saddr</var></dt> 
<dd>A string representation of the source address.</dd> 
<dt><var>string ipv4_daddr</var></dt> 
<dd>A string representation of the destination address.</dd> 
<dt><var>ipha_t *ipv4_hdr</var></dt> 
<dd>A pointer to the raw IPv4 header.</dd>
</dl> <p>The <var>ipv6info_t</var> argument contains the fields of the IP header for IPv6 packets. Its fields are not set for IPv4 packets; as with the <var>ipv4info_t</var> argument, the <code>ip_ver</code>() field should be used to determine whether this argument is valid. Its fields are:</p> <dl> 
<dt><var>uint8_t ipv6_ver</var></dt> 
<dd>IP version. This will always be 6 for IPv6 packets.</dd> 
<dt><var>uint8_t ipv6_tclass</var></dt> 
<dd>The traffic class, used to set the differentiated services codepoint and extended congestion notification flags.</dd> 
<dt><var>uint32_t ipv6_flow</var></dt> 
<dd>The flow label of the packet.</dd> 
<dt><var>uint16_t ipv6_plen</var></dt> 
<dd>The IP payload size, including extension headers, in bytes.</dd> 
<dt><var>uint8_t ipv6_nexthdr</var></dt> 
<dd>An identifier for the type of the next header.</dd> 
<dt><var>string ipv6_nextstr</var></dt> 
<dd>A string representation of the type of the next header.</dd> 
<dt><var>uint8_t ipv6_hlim</var></dt> 
<dd>The hop limit.</dd> 
<dt><var>ip6_addr_t *ipv6_src</var></dt> 
<dd>IPv6 source address.</dd> 
<dt><var>ip6_addr_t *ipv6_dst</var></dt> 
<dd>IPv6 destination address.</dd> 
<dt><var>string ipv6_saddr</var></dt> 
<dd>A string representation of the source address.</dd> 
<dt><var>string ipv6_daddr</var></dt> 
<dd>A string representation of the destination address.</dd> 
<dt><var>struct ip6_hdr *ipv6_hdr</var></dt> 
<dd>A pointer to the raw IPv6 header.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/usr/lib/dtrace/ip.d</dt> 
<dd>DTrace type and translator definitions for the <code>ip</code> provider.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following script counts received packets by remote host address.</p> <pre>ip:::receive
{
        @num[args[2]-&gt;ip_saddr] = count();
}</pre> <p>This script will print some details of each IP packet as it is sent or received by the kernel:</p> <pre>#pragma D option quiet
#pragma D option switchrate=10Hz

dtrace:::BEGIN
{
        printf(&quot; %10s %30s    %-30s %8s %6s\n&quot;, &quot;DELTA(us)&quot;, &quot;SOURCE&quot;,
            &quot;DEST&quot;, &quot;INT&quot;, &quot;BYTES&quot;);
        last = timestamp;
}

ip:::send
{
        this-&gt;elapsed = (timestamp - last) / 1000;
        printf(&quot; %10d %30s -&gt; %-30s %8s %6d\n&quot;, this-&gt;elapsed,
            args[2]-&gt;ip_saddr, args[2]-&gt;ip_daddr, args[3]-&gt;if_name,
            args[2]-&gt;ip_plength);
        last = timestamp;
}

ip:::receive
{
        this-&gt;elapsed = (timestamp - last) / 1000;
        printf(&quot; %10d %30s &lt;- %-30s %8s %6d\n&quot;, this-&gt;elapsed,
            args[2]-&gt;ip_daddr, args[2]-&gt;ip_saddr, args[3]-&gt;if_name,
            args[2]-&gt;ip_plength);
        last = timestamp;
}</pre> <h2>COMPATIBILITY</h2>
<p>This provider is compatible with the <code>ip</code> providers found in Solaris and Darwin.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-dtrace/">dtrace</a>(1), dtrace_tcp(4), dtrace_udp(4), ip(4), ip6(4), ifnet(9), SDT(9)</p> <h2>HISTORY</h2>
<p>The <code>ip</code> provider first appeared in FreeBSD 10.0.</p> <h2>AUTHORS</h2>
<p>This manual page was written by Mark Johnston &lt;<a href="mailto:markj@FreeBSD.org">markj@FreeBSD.org</a>&gt;.</p>

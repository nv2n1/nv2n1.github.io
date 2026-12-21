---
title: "tc-csum(8)"
name: "tc-csum"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tc-csum/"
description: "csum – checksum update action"
---

<p>csum – checksum update action</p> <h2>SYNOPSIS</h2>
<p>tc ... action csum UPDATE</p><p>UPDATE := TARGET [ UPDATE ]</p><p>TARGET := { ip4h | icmp | igmp | tcp | udp | udplite | sctp | SWEETS }</p><p>SWEETS := { and | or | + }</p><h2>DESCRIPTION</h2>
<p>The <b>csum</b> action triggers checksum recalculation of specified packet headers. It is commonly used to fix incorrect checksums after the <b>pedit</b> action has modified the packet content.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>TARGET</i></dt> 
<dd>Specify which headers to update: IPv4 header (<b>ip4h</b>), ICMP header (<b>icmp</b>), IGMP header (<b>igmp</b>), TCP header (<b>tcp</b>), UDP header (<b>udp</b>), UDPLite header (<b>udplite</b>) or SCTP header (<b>sctp</b>).</dd> 
<dt><b>SWEETS</b></dt> 
<dd>These are merely syntactic sugar and ignored internally.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following performs stateless NAT for incoming packets from 192.0.2.100 to new destination 198.51.100.1. Assuming these are UDP packets, both IP and UDP checksums have to be recalculated:</p>
 <pre># tc qdisc add dev eth0 ingress handle ffff:
# tc filter add dev eth0 prio 1 protocol ip parent ffff: \
	u32 match ip src 192.0.2.100/32 flowid :1 \
	action pedit munge ip dst set 198.51.100.1 pipe \
	csum ip and udp
</pre>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-tc/">tc</a></b>(8), <b><a href="/docs/linux/man/8-tc-pedit/">tc-pedit</a></b>(8)</p>

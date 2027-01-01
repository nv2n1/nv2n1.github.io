---
title: "RTE_PTYPE_INNER_L3_IPV6_EXT_UNKNOWN(3)"
name: "rte_ptype_inner_l3_ipv6_ext_unknown"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_ptype_inner_l3_ipv6_ext_unknown/"
description: "rte_mbuf_ptype.h"
---

<p>rte_mbuf_ptype.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stddef.h&gt;
#include &lt;stdint.h&gt;</code></pre><h3>Macros</h3><pre><code>#define RTE_PTYPE_UNKNOWN 0x00000000
#define RTE_PTYPE_L2_ETHER 0x00000001
#define RTE_PTYPE_L2_ETHER_TIMESYNC 0x00000002
#define RTE_PTYPE_L2_ETHER_ARP 0x00000003
#define RTE_PTYPE_L2_ETHER_LLDP 0x00000004
#define RTE_PTYPE_L2_ETHER_NSH 0x00000005
#define RTE_PTYPE_L2_ETHER_VLAN 0x00000006
#define RTE_PTYPE_L2_ETHER_QINQ 0x00000007
#define RTE_PTYPE_L2_ETHER_PPPOE 0x00000008
#define RTE_PTYPE_L2_ETHER_FCOE 0x00000009
#define RTE_PTYPE_L2_ETHER_MPLS 0x0000000a
#define RTE_PTYPE_L2_MASK 0x0000000f
#define RTE_PTYPE_L3_IPV4 0x00000010
#define RTE_PTYPE_L3_IPV4_EXT 0x00000030
#define RTE_PTYPE_L3_IPV6 0x00000040
#define RTE_PTYPE_L3_IPV4_EXT_UNKNOWN 0x00000090
#define RTE_PTYPE_L3_IPV6_EXT 0x000000c0
#define RTE_PTYPE_L3_IPV6_EXT_UNKNOWN 0x000000e0
#define RTE_PTYPE_L3_MASK 0x000000f0
#define RTE_PTYPE_L4_TCP 0x00000100
#define RTE_PTYPE_L4_UDP 0x00000200
#define RTE_PTYPE_L4_FRAG 0x00000300
#define RTE_PTYPE_L4_SCTP 0x00000400
#define RTE_PTYPE_L4_ICMP 0x00000500
#define RTE_PTYPE_L4_NONFRAG 0x00000600
#define RTE_PTYPE_L4_IGMP 0x00000700
#define RTE_PTYPE_L4_ESP 0x00000800
#define RTE_PTYPE_L4_MASK 0x00000f00
#define RTE_PTYPE_TUNNEL_IP 0x00001000
#define RTE_PTYPE_TUNNEL_GRE 0x00002000
#define RTE_PTYPE_TUNNEL_VXLAN 0x00003000
#define RTE_PTYPE_TUNNEL_NVGRE 0x00004000
#define RTE_PTYPE_TUNNEL_GENEVE 0x00005000
#define RTE_PTYPE_TUNNEL_GRENAT 0x00006000
#define RTE_PTYPE_TUNNEL_GTPC 0x00007000
#define RTE_PTYPE_TUNNEL_GTPU 0x00008000
#define RTE_PTYPE_TUNNEL_ESP 0x00009000
#define RTE_PTYPE_TUNNEL_L2TP 0x0000a000
#define RTE_PTYPE_TUNNEL_VXLAN_GPE 0x0000b000
#define RTE_PTYPE_TUNNEL_MPLS_IN_GRE 0x0000c000
#define RTE_PTYPE_TUNNEL_MPLS_IN_UDP 0x0000d000
#define RTE_PTYPE_TUNNEL_MASK 0x0000f000
#define RTE_PTYPE_INNER_L2_ETHER 0x00010000
#define RTE_PTYPE_INNER_L2_ETHER_VLAN 0x00020000
#define RTE_PTYPE_INNER_L2_ETHER_QINQ 0x00030000
#define RTE_PTYPE_INNER_L2_MASK 0x000f0000
#define RTE_PTYPE_INNER_L3_IPV4 0x00100000
#define RTE_PTYPE_INNER_L3_IPV4_EXT 0x00200000
#define RTE_PTYPE_INNER_L3_IPV6 0x00300000
#define RTE_PTYPE_INNER_L3_IPV4_EXT_UNKNOWN 0x00400000
#define RTE_PTYPE_INNER_L3_IPV6_EXT 0x00500000
#define RTE_PTYPE_INNER_L3_IPV6_EXT_UNKNOWN 0x00600000
#define RTE_PTYPE_INNER_L3_MASK 0x00f00000
#define RTE_PTYPE_INNER_L4_TCP 0x01000000
#define RTE_PTYPE_INNER_L4_UDP 0x02000000
#define RTE_PTYPE_INNER_L4_FRAG 0x03000000
#define RTE_PTYPE_INNER_L4_SCTP 0x04000000
#define RTE_PTYPE_INNER_L4_ICMP 0x05000000
#define RTE_PTYPE_INNER_L4_NONFRAG 0x06000000
#define RTE_PTYPE_INNER_L4_ESP 0x08000000
#define RTE_PTYPE_INNER_L4_MASK 0x0f000000
#define RTE_PTYPE_ALL_MASK 0x0fffffff
#define RTE_ETH_IS_IPV4_HDR(ptype)
#define RTE_ETH_IS_IPV6_HDR(ptype)</code></pre><h3>Functions</h3><pre><code>const char * rte_get_ptype_l2_name (uint32_t ptype)
const char * rte_get_ptype_l3_name (uint32_t ptype)
const char * rte_get_ptype_l4_name (uint32_t ptype)
const char * rte_get_ptype_tunnel_name (uint32_t ptype)
const char * rte_get_ptype_inner_l2_name (uint32_t ptype)
const char * rte_get_ptype_inner_l3_name (uint32_t ptype)
const char * rte_get_ptype_inner_l4_name (uint32_t ptype)
int rte_get_ptype_name (uint32_t ptype, char *buf, size_t buflen)</code></pre><h2>Detailed Description</h2>
<p>RTE Mbuf Packet Types</p>

<p>This file contains declarations for features related to mbuf packet types. The packet type gives information about the data carried by the mbuf, and is stored in the mbuf in a 32 bits field.</p>

<p>The 32 bits are divided into several fields to mark packet types. Note that each field is indexical.</p>
<ul> <li>Bit 3:0 is for L2 types.</li> <li>Bit 7:4 is for L3 or outer L3 (for tunneling case) types.</li> <li>Bit 11:8 is for L4 or outer L4 (for tunneling case) types.</li> <li>Bit 15:12 is for tunnel types.</li> <li>Bit 19:16 is for inner L2 types.</li> <li>Bit 23:20 is for inner L3 types.</li> <li>Bit 27:24 is for inner L4 types.</li> <li>Bit 31:28 is reserved.</li>
</ul>
<p>To be compatible with Vector PMD, RTE_PTYPE_L3_IPV4, RTE_PTYPE_L3_IPV4_EXT, RTE_PTYPE_L3_IPV6, RTE_PTYPE_L3_IPV6_EXT, RTE_PTYPE_L4_TCP, RTE_PTYPE_L4_UDP and RTE_PTYPE_L4_SCTP should be kept as below in a contiguous 7 bits.</p>

<p>Note that L3 types values are selected for checking IPV4/IPV6 header from performance point of view. Reading annotations of RTE_ETH_IS_IPV4_HDR and RTE_ETH_IS_IPV6_HDR is needed for any future changes of L3 type values.</p>

<p>Note that the packet types of the same packet recognized by different hardware may be different, as different hardware may have different capability of packet type recognition.</p>

<p>examples: &lt;'ether type'=0x0800 | 'version'=4, 'protocol'=0x29 | 'version'=6, 'next header'=0x3A | 'ICMPv6 header'&gt; will be recognized on i40e hardware as packet type combination of, RTE_PTYPE_L2_ETHER | RTE_PTYPE_L3_IPV4_EXT_UNKNOWN | RTE_PTYPE_TUNNEL_IP | RTE_PTYPE_INNER_L3_IPV6_EXT_UNKNOWN | RTE_PTYPE_INNER_L4_ICMP.</p>

<p>&lt;'ether type'=0x86DD | 'version'=6, 'next header'=0x2F | 'GRE header' | 'version'=6, 'next header'=0x11 | 'UDP header'&gt; will be recognized on i40e hardware as packet type combination of, RTE_PTYPE_L2_ETHER | RTE_PTYPE_L3_IPV6_EXT_UNKNOWN | RTE_PTYPE_TUNNEL_GRENAT | RTE_PTYPE_INNER_L3_IPV6_EXT_UNKNOWN | RTE_PTYPE_INNER_L4_UDP.</p>
<p>Definition in file <b>rte_mbuf_ptype.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_PTYPE_UNKNOWN 0x00000000</h3>
<p>No packet type information.</p>
<p>Definition at line <b>75</b> of file <b>rte_mbuf_ptype.h</b>.</p> <h3>#define RTE_PTYPE_L2_ETHER 0x00000001</h3>
<p>Ethernet packet type. It is used for outer packet for tunneling cases.</p>

<p>Packet format: &lt;'ether type'=[0x0800|0x86DD]&gt;</p>
<p>Definition at line <b>83</b> of file <b>rte_mbuf_ptype.h</b>.</p> <h3>#define RTE_PTYPE_L2_ETHER_TIMESYNC 0x00000002</h3>
<p>Ethernet packet type for time sync.</p>

<p>Packet format: &lt;'ether type'=0x88F7&gt;</p>
<p>Definition at line <b>90</b> of file <b>rte_mbuf_ptype.h</b>.</p> <h3>#define RTE_PTYPE_L2_ETHER_ARP 0x00000003</h3>
<p>ARP (Address Resolution Protocol) packet type.</p>

<p>Packet format: &lt;'ether type'=0x0806&gt;</p>
<p>Definition at line <b>97</b> of file <b>rte_mbuf_ptype.h</b>.</p> <h3>#define RTE_PTYPE_L2_ETHER_LLDP 0x00000004</h3>
<p>LLDP (Link Layer Discovery Protocol) packet type.</p>

<p>Packet format: &lt;'ether type'=0x88CC&gt;</p>
<p>Definition at line <b>104</b> of file <b>rte_mbuf_ptype.h</b>.</p> <h3>#define RTE_PTYPE_L2_ETHER_NSH 0x00000005</h3>
<p>NSH (Network Service Header) packet type.</p>

<p>Packet format: &lt;'ether type'=0x894F&gt;</p>
<p>Definition at line <b>111</b> of file <b>rte_mbuf_ptype.h</b>.</p> <h3>#define RTE_PTYPE_L2_ETHER_VLAN 0x00000006</h3>
<p>VLAN packet type.</p>

<p>Packet format: &lt;'ether type'=[0x8100]&gt;</p>
<p>Definition at line <b>118</b> of file <b>rte_mbuf_ptype.h</b>.</p> <h3>#define RTE_PTYPE_L2_ETHER_QINQ 0x00000007</h3>
<p>QinQ packet type.</p>

<p>Packet format: &lt;'ether type'=[0x88A8]&gt;</p>
<p>Definition at line <b>125</b> of file <b>rte_mbuf_ptype.h</b>.</p> <h3>#define RTE_PTYPE_L2_ETHER_PPPOE 0x00000008</h3>
<p>PPPOE packet type.</p>

<p>Packet format: &lt;'ether type'=[0x8863|0x8864]&gt;</p>
<p>Definition at line <b>132</b> of file <b>rte_mbuf_ptype.h</b>.</p> <h3>#define RTE_PTYPE_L2_ETHER_FCOE 0x00000009</h3>
<p>FCoE packet type.</p>

<p>Packet format: &lt;'ether type'=[0x8906]&gt;</p>
<p>Definition at line <b>139</b> of file <b>rte_mbuf_ptype.h</b>.</p> <h3>#define RTE_PTYPE_L2_ETHER_MPLS 0x0000000a</h3>
<p>MPLS packet type.</p>

<p>Packet format: &lt;'ether type'=[0x8847|0x8848]&gt;</p>
<p>Definition at line <b>146</b> of file <b>rte_mbuf_ptype.h</b>.</p> <h3>#define RTE_PTYPE_L2_MASK 0x0000000f</h3>
<p>Mask of layer 2 packet types. It is used for outer packet for tunneling cases.</p>
<p>Definition at line <b>151</b> of file <b>rte_mbuf_ptype.h</b>.</p> <h3>#define RTE_PTYPE_L3_IPV4 0x00000010</h3>
<p>IP (Internet Protocol) version 4 packet type. It is used for outer packet for tunneling cases, and does not contain any header option.</p>

<p>Packet format: &lt;'ether type'=0x0800 | 'version'=4, 'ihl'=5&gt;</p>
<p>Definition at line <b>161</b> of file <b>rte_mbuf_ptype.h</b>.</p> <h3>#define RTE_PTYPE_L3_IPV4_EXT 0x00000030</h3>
<p>IP (Internet Protocol) version 4 packet type. It is used for outer packet for tunneling cases, and contains header options.</p>

<p>Packet format: &lt;'ether type'=0x0800 | 'version'=4, 'ihl'=[6-15], 'options'&gt;</p>
<p>Definition at line <b>171</b> of file <b>rte_mbuf_ptype.h</b>.</p> <h3>#define RTE_PTYPE_L3_IPV6 0x00000040</h3>
<p>IP (Internet Protocol) version 6 packet type. It is used for outer packet for tunneling cases, and does not contain any extension header.</p>

<p>Packet format: &lt;'ether type'=0x86DD | 'version'=6, 'next header'=0x3B&gt;</p>
<p>Definition at line <b>181</b> of file <b>rte_mbuf_ptype.h</b>.</p> <h3>#define RTE_PTYPE_L3_IPV4_EXT_UNKNOWN 0x00000090</h3>
<p>IP (Internet Protocol) version 4 packet type. It is used for outer packet for tunneling cases, and may or maynot contain header options.</p>

<p>Packet format: &lt;'ether type'=0x0800 | 'version'=4, 'ihl'=[5-15], &lt;'options'&gt;&gt;</p>
<p>Definition at line <b>191</b> of file <b>rte_mbuf_ptype.h</b>.</p> <h3>#define RTE_PTYPE_L3_IPV6_EXT 0x000000c0</h3>
<p>IP (Internet Protocol) version 6 packet type. It is used for outer packet for tunneling cases, and contains extension headers.</p>

<p>Packet format: &lt;'ether type'=0x86DD | 'version'=6, 'next header'=[0x0|0x2B|0x2C|0x32|0x33|0x3C|0x87], 'extension headers'&gt;</p>
<p>Definition at line <b>202</b> of file <b>rte_mbuf_ptype.h</b>.</p> <h3>#define RTE_PTYPE_L3_IPV6_EXT_UNKNOWN 0x000000e0</h3>
<p>IP (Internet Protocol) version 6 packet type. It is used for outer packet for tunneling cases, and may or maynot contain extension headers.</p>

<p>Packet format: &lt;'ether type'=0x86DD | 'version'=6, 'next header'=[0x3B|0x0|0x2B|0x2C|0x32|0x33|0x3C|0x87], &lt;'extension headers'&gt;&gt;</p>
<p>Definition at line <b>213</b> of file <b>rte_mbuf_ptype.h</b>.</p> <h3>#define RTE_PTYPE_L3_MASK 0x000000f0</h3>
<p>Mask of layer 3 packet types. It is used for outer packet for tunneling cases.</p>
<p>Definition at line <b>218</b> of file <b>rte_mbuf_ptype.h</b>.</p> <h3>#define RTE_PTYPE_L4_TCP 0x00000100</h3>
<p>TCP (Transmission Control Protocol) packet type. It is used for outer packet for tunneling cases.</p>

<p>Packet format: &lt;'ether type'=0x0800 | 'version'=4, 'protocol'=6, 'MF'=0, 'frag_offset'=0&gt; or, &lt;'ether type'=0x86DD | 'version'=6, 'next header'=6&gt;</p>
<p>Definition at line <b>230</b> of file <b>rte_mbuf_ptype.h</b>.</p> <h3>#define RTE_PTYPE_L4_UDP 0x00000200</h3>
<p>UDP (User Datagram Protocol) packet type. It is used for outer packet for tunneling cases.</p>

<p>Packet format: &lt;'ether type'=0x0800 | 'version'=4, 'protocol'=17, 'MF'=0, 'frag_offset'=0&gt; or, &lt;'ether type'=0x86DD | 'version'=6, 'next header'=17&gt;</p>
<p>Definition at line <b>242</b> of file <b>rte_mbuf_ptype.h</b>.</p> <h3>#define RTE_PTYPE_L4_FRAG 0x00000300</h3>
<p>Fragmented IP (Internet Protocol) packet type. It is used for outer packet for tunneling cases.</p>

<p>It refers to those packets of any IP types, which can be recognized as fragmented. A fragmented packet cannot be recognized as any other L4 types (RTE_PTYPE_L4_TCP, RTE_PTYPE_L4_UDP, RTE_PTYPE_L4_SCTP, RTE_PTYPE_L4_ICMP, RTE_PTYPE_L4_NONFRAG, RTE_PTYPE_L4_IGMP, RTE_PTYPE_L4_ESP).</p>

<p>Packet format: &lt;'ether type'=0x0800 | 'version'=4, 'MF'=1&gt; or, &lt;'ether type'=0x0800 | 'version'=4, 'frag_offset'!=0&gt; or, &lt;'ether type'=0x86DD | 'version'=6, 'next header'=44&gt;</p>
<p>Definition at line <b>262</b> of file <b>rte_mbuf_ptype.h</b>.</p> <h3>#define RTE_PTYPE_L4_SCTP 0x00000400</h3>
<p>SCTP (Stream Control Transmission Protocol) packet type. It is used for outer packet for tunneling cases.</p>

<p>Packet format: &lt;'ether type'=0x0800 | 'version'=4, 'protocol'=132, 'MF'=0, 'frag_offset'=0&gt; or, &lt;'ether type'=0x86DD | 'version'=6, 'next header'=132&gt;</p>
<p>Definition at line <b>274</b> of file <b>rte_mbuf_ptype.h</b>.</p> <h3>#define RTE_PTYPE_L4_ICMP 0x00000500</h3>
<p>ICMP (Internet Control Message Protocol) packet type. It is used for outer packet for tunneling cases.</p>

<p>Packet format: &lt;'ether type'=0x0800 | 'version'=4, 'protocol'=1, 'MF'=0, 'frag_offset'=0&gt; or, &lt;'ether type'=0x86DD | 'version'=6, 'next header'=1&gt;</p>
<p>Definition at line <b>286</b> of file <b>rte_mbuf_ptype.h</b>.</p> <h3>#define RTE_PTYPE_L4_NONFRAG 0x00000600</h3>
<p>Non-fragmented IP (Internet Protocol) packet type. It is used for outer packet for tunneling cases.</p>

<p>It refers to those packets of any IP types, while cannot be recognized as any of above L4 types (RTE_PTYPE_L4_TCP, RTE_PTYPE_L4_UDP, RTE_PTYPE_L4_FRAG (for IPv6), RTE_PTYPE_L4_SCTP, RTE_PTYPE_L4_ICMP, RTE_PTYPE_L4_IGMP (for IPv4), RTE_PTYPE_L4_ESP).</p>

<p>Packet format: &lt;'ether type'=0x0800 | 'version'=4, 'protocol'!=[1|2|6|17|50|132], 'MF'=0, 'frag_offset'=0&gt; or, &lt;'ether type'=0x86DD | 'version'=6, 'next header'!=[1|6|17|44|50|132]&gt;</p>
<p>Definition at line <b>303</b> of file <b>rte_mbuf_ptype.h</b>.</p> <h3>#define RTE_PTYPE_L4_IGMP 0x00000700</h3>
<p>IGMP (Internet Group Management Protocol) packet type.</p>

<p>Packet format: &lt;'ether type'=0x0800 | 'version'=4, 'protocol'=2, 'MF'=0, 'frag_offset'=0&gt;</p>
<p>Definition at line <b>311</b> of file <b>rte_mbuf_ptype.h</b>.</p> <h3>#define RTE_PTYPE_L4_ESP 0x00000800</h3>
<p>ESP (IP Encapsulating Security Payload) transport packet type.</p>

<p>Packet format: &lt;'ether type'=0x0800 | 'version'=4, 'protocol'=50, 'MF'=0, 'frag_offset'=0&gt; or, &lt;'ether type'=0x86DD | 'version'=6, 'next header'=50&gt;</p>
<p>Definition at line <b>322</b> of file <b>rte_mbuf_ptype.h</b>.</p> <h3>#define RTE_PTYPE_L4_MASK 0x00000f00</h3>
<p>Mask of layer 4 packet types. It is used for outer packet for tunneling cases.</p>
<p>Definition at line <b>327</b> of file <b>rte_mbuf_ptype.h</b>.</p> <h3>#define RTE_PTYPE_TUNNEL_IP 0x00001000</h3>
<p>IP (Internet Protocol) in IP (Internet Protocol) tunneling packet type.</p>

<p>Packet format: &lt;'ether type'=0x0800 | 'version'=4, 'protocol'=[4|41]&gt; or, &lt;'ether type'=0x86DD | 'version'=6, 'next header'=[4|41]&gt;</p>
<p>Definition at line <b>338</b> of file <b>rte_mbuf_ptype.h</b>.</p> <h3>#define RTE_PTYPE_TUNNEL_GRE 0x00002000</h3>
<p>GRE (Generic Routing Encapsulation) tunneling packet type.</p>

<p>Packet format: &lt;'ether type'=0x0800 | 'version'=4, 'protocol'=47&gt; or, &lt;'ether type'=0x86DD | 'version'=6, 'next header'=47&gt;</p>
<p>Definition at line <b>349</b> of file <b>rte_mbuf_ptype.h</b>.</p> <h3>#define RTE_PTYPE_TUNNEL_VXLAN 0x00003000</h3>
<p>VXLAN (Virtual eXtensible Local Area Network) tunneling packet type.</p>

<p>Packet format: &lt;'ether type'=0x0800 | 'version'=4, 'protocol'=17 | 'destination port'=4789&gt; or, &lt;'ether type'=0x86DD | 'version'=6, 'next header'=17 | 'destination port'=4789&gt;</p>
<p>Definition at line <b>362</b> of file <b>rte_mbuf_ptype.h</b>.</p> <h3>#define RTE_PTYPE_TUNNEL_NVGRE 0x00004000</h3>
<p>NVGRE (Network Virtualization using Generic Routing Encapsulation) tunneling packet type.</p>

<p>Packet format: &lt;'ether type'=0x0800 | 'version'=4, 'protocol'=47 | 'protocol type'=0x6558&gt; or, &lt;'ether type'=0x86DD | 'version'=6, 'next header'=47 | 'protocol type'=0x6558'&gt;</p>
<p>Definition at line <b>376</b> of file <b>rte_mbuf_ptype.h</b>.</p> <h3>#define RTE_PTYPE_TUNNEL_GENEVE 0x00005000</h3>
<p>GENEVE (Generic Network Virtualization Encapsulation) tunneling packet type.</p>

<p>Packet format: &lt;'ether type'=0x0800 | 'version'=4, 'protocol'=17 | 'destination port'=6081&gt; or, &lt;'ether type'=0x86DD | 'version'=6, 'next header'=17 | 'destination port'=6081&gt;</p>
<p>Definition at line <b>389</b> of file <b>rte_mbuf_ptype.h</b>.</p> <h3>#define RTE_PTYPE_TUNNEL_GRENAT 0x00006000</h3>
<p>Tunneling packet type of Teredo, VXLAN (Virtual eXtensible Local Area Network) or GRE (Generic Routing Encapsulation) could be recognized as this packet type, if they can not be recognized independently as of hardware capability.</p>
<p>Definition at line <b>396</b> of file <b>rte_mbuf_ptype.h</b>.</p> <h3>#define RTE_PTYPE_TUNNEL_GTPC 0x00007000</h3>
<p>GTP-C (GPRS Tunnelling Protocol) control tunneling packet type. Packet format: &lt;'ether type'=0x0800 | 'version'=4, 'protocol'=17 | 'destination port'=2123&gt; or, &lt;'ether type'=0x86DD | 'version'=6, 'next header'=17 | 'destination port'=2123&gt; or, &lt;'ether type'=0x0800 | 'version'=4, 'protocol'=17 | 'source port'=2123&gt; or, &lt;'ether type'=0x86DD | 'version'=6, 'next header'=17 | 'source port'=2123&gt;</p>
<p>Definition at line <b>416</b> of file <b>rte_mbuf_ptype.h</b>.</p> <h3>#define RTE_PTYPE_TUNNEL_GTPU 0x00008000</h3>
<p>GTP-U (GPRS Tunnelling Protocol) user data tunneling packet type. Packet format: &lt;'ether type'=0x0800 | 'version'=4, 'protocol'=17 | 'destination port'=2152&gt; or, &lt;'ether type'=0x86DD | 'version'=6, 'next header'=17 | 'destination port'=2152&gt;</p>
<p>Definition at line <b>428</b> of file <b>rte_mbuf_ptype.h</b>.</p> <h3>#define RTE_PTYPE_TUNNEL_ESP 0x00009000</h3>
<p>ESP (IP Encapsulating Security Payload) tunneling packet type.</p>

<p>Packet format: &lt;'ether type'=0x0800 | 'version'=4, 'protocol'=50&gt; or, &lt;'ether type'=0x86DD | 'version'=6, 'next header'=50&gt;</p>
<p>Definition at line <b>439</b> of file <b>rte_mbuf_ptype.h</b>.</p> <h3>#define RTE_PTYPE_TUNNEL_L2TP 0x0000a000</h3>
<p>L2TP (Layer 2 Tunneling Protocol) tunneling packet type.</p>

<p>Packet format: &lt;'ether type'=0x0800 | 'version'=4, 'protocol'=17&gt; | 'destination port'=1701&gt; or, &lt;'ether type'=0x86DD | 'version'=6, 'next header'=17 | 'destination port'=1701&gt; or, &lt;'ether type'=0x0800 | 'version'=4, 'protocol'=115&gt; or, &lt;'ether type'=0x86DD | 'version'=6, 'protocol'=115&gt;</p>
<p>Definition at line <b>458</b> of file <b>rte_mbuf_ptype.h</b>.</p> <h3>#define RTE_PTYPE_TUNNEL_VXLAN_GPE 0x0000b000</h3>
<p>VXLAN-GPE (VXLAN Generic Protocol Extension) tunneling packet type.</p>

<p>Packet format: &lt;'ether type'=0x0800 | 'version'=4, 'protocol'=17 | 'destination port'=4790&gt; or, &lt;'ether type'=0x86DD | 'version'=6, 'next header'=17 | 'destination port'=4790&gt;</p>
<p>Definition at line <b>471</b> of file <b>rte_mbuf_ptype.h</b>.</p> <h3>#define RTE_PTYPE_TUNNEL_MPLS_IN_GRE 0x0000c000</h3>
<p>MPLS-in-GRE tunneling packet type (RFC 4023).</p>

<p>Packet format: &lt;'ether type'=0x0800 | 'version'=4, 'protocol'=47 | 'protocol'=0x8847&gt; or, &lt;'ether type'=0x0800 | 'version'=4, 'protocol'=47 | 'protocol'=0x8848&gt; or, &lt;'ether type'=0x86DD | 'version'=6, 'protocol'=47 | 'protocol'=0x8847&gt; or, &lt;'ether type'=0x86DD | 'version'=6, 'next header'=47 | 'protocol'=0x8848&gt;</p>
<p>Definition at line <b>492</b> of file <b>rte_mbuf_ptype.h</b>.</p> <h3>#define RTE_PTYPE_TUNNEL_MPLS_IN_UDP 0x0000d000</h3>
<p>MPLS-in-UDP tunneling packet type (RFC 7510).</p>

<p>Packet format: &lt;'ether type'=0x0800 | 'version'=4, 'protocol'=17 | 'destination port'=6635&gt; or, &lt;'ether type'=0x86DD | 'version'=6, 'next header'=17 | 'destination port'=6635&gt;</p>
<p>Definition at line <b>505</b> of file <b>rte_mbuf_ptype.h</b>.</p> <h3>#define RTE_PTYPE_TUNNEL_MASK 0x0000f000</h3>
<p>Mask of tunneling packet types.</p>
<p>Definition at line <b>509</b> of file <b>rte_mbuf_ptype.h</b>.</p> <h3>#define RTE_PTYPE_INNER_L2_ETHER 0x00010000</h3>
<p>Ethernet packet type. It is used for inner packet type only.</p>

<p>Packet format (inner only): &lt;'ether type'=[0x800|0x86DD]&gt;</p>
<p>Definition at line <b>517</b> of file <b>rte_mbuf_ptype.h</b>.</p> <h3>#define RTE_PTYPE_INNER_L2_ETHER_VLAN 0x00020000</h3>
<p>Ethernet packet type with VLAN (Virtual Local Area Network) tag.</p>

<p>Packet format (inner only): &lt;'ether type'=[0x800|0x86DD], vlan=[1-4095]&gt;</p>
<p>Definition at line <b>524</b> of file <b>rte_mbuf_ptype.h</b>.</p> <h3>#define RTE_PTYPE_INNER_L2_ETHER_QINQ 0x00030000</h3>
<p>QinQ packet type.</p>

<p>Packet format: &lt;'ether type'=[0x88A8]&gt;</p>
<p>Definition at line <b>531</b> of file <b>rte_mbuf_ptype.h</b>.</p> <h3>#define RTE_PTYPE_INNER_L2_MASK 0x000f0000</h3>
<p>Mask of inner layer 2 packet types.</p>
<p>Definition at line <b>535</b> of file <b>rte_mbuf_ptype.h</b>.</p> <h3>#define RTE_PTYPE_INNER_L3_IPV4 0x00100000</h3>
<p>IP (Internet Protocol) version 4 packet type. It is used for inner packet only, and does not contain any header option.</p>

<p>Packet format (inner only): &lt;'ether type'=0x0800 | 'version'=4, 'ihl'=5&gt;</p>
<p>Definition at line <b>544</b> of file <b>rte_mbuf_ptype.h</b>.</p> <h3>#define RTE_PTYPE_INNER_L3_IPV4_EXT 0x00200000</h3>
<p>IP (Internet Protocol) version 4 packet type. It is used for inner packet only, and contains header options.</p>

<p>Packet format (inner only): &lt;'ether type'=0x0800 | 'version'=4, 'ihl'=[6-15], 'options'&gt;</p>
<p>Definition at line <b>553</b> of file <b>rte_mbuf_ptype.h</b>.</p> <h3>#define RTE_PTYPE_INNER_L3_IPV6 0x00300000</h3>
<p>IP (Internet Protocol) version 6 packet type. It is used for inner packet only, and does not contain any extension header.</p>

<p>Packet format (inner only): &lt;'ether type'=0x86DD | 'version'=6, 'next header'=0x3B&gt;</p>
<p>Definition at line <b>562</b> of file <b>rte_mbuf_ptype.h</b>.</p> <h3>#define RTE_PTYPE_INNER_L3_IPV4_EXT_UNKNOWN 0x00400000</h3>
<p>IP (Internet Protocol) version 4 packet type. It is used for inner packet only, and may or maynot contain header options.</p>

<p>Packet format (inner only): &lt;'ether type'=0x0800 | 'version'=4, 'ihl'=[5-15], &lt;'options'&gt;&gt;</p>
<p>Definition at line <b>571</b> of file <b>rte_mbuf_ptype.h</b>.</p> <h3>#define RTE_PTYPE_INNER_L3_IPV6_EXT 0x00500000</h3>
<p>IP (Internet Protocol) version 6 packet type. It is used for inner packet only, and contains extension headers.</p>

<p>Packet format (inner only): &lt;'ether type'=0x86DD | 'version'=6, 'next header'=[0x0|0x2B|0x2C|0x32|0x33|0x3C|0x87], 'extension headers'&gt;</p>
<p>Definition at line <b>581</b> of file <b>rte_mbuf_ptype.h</b>.</p> <h3>#define RTE_PTYPE_INNER_L3_IPV6_EXT_UNKNOWN 0x00600000</h3>
<p>IP (Internet Protocol) version 6 packet type. It is used for inner packet only, and may or maynot contain extension headers.</p>

<p>Packet format (inner only): &lt;'ether type'=0x86DD | 'version'=6, 'next header'=[0x3B|0x0|0x2B|0x2C|0x32|0x33|0x3C|0x87], &lt;'extension headers'&gt;&gt;</p>
<p>Definition at line <b>592</b> of file <b>rte_mbuf_ptype.h</b>.</p> <h3>#define RTE_PTYPE_INNER_L3_MASK 0x00f00000</h3>
<p>Mask of inner layer 3 packet types.</p>
<p>Definition at line <b>596</b> of file <b>rte_mbuf_ptype.h</b>.</p> <h3>#define RTE_PTYPE_INNER_L4_TCP 0x01000000</h3>
<p>TCP (Transmission Control Protocol) packet type. It is used for inner packet only.</p>

<p>Packet format (inner only): &lt;'ether type'=0x0800 | 'version'=4, 'protocol'=6, 'MF'=0, 'frag_offset'=0&gt; or, &lt;'ether type'=0x86DD | 'version'=6, 'next header'=6&gt;</p>
<p>Definition at line <b>608</b> of file <b>rte_mbuf_ptype.h</b>.</p> <h3>#define RTE_PTYPE_INNER_L4_UDP 0x02000000</h3>
<p>UDP (User Datagram Protocol) packet type. It is used for inner packet only.</p>

<p>Packet format (inner only): &lt;'ether type'=0x0800 | 'version'=4, 'protocol'=17, 'MF'=0, 'frag_offset'=0&gt; or, &lt;'ether type'=0x86DD | 'version'=6, 'next header'=17&gt;</p>
<p>Definition at line <b>620</b> of file <b>rte_mbuf_ptype.h</b>.</p> <h3>#define RTE_PTYPE_INNER_L4_FRAG 0x03000000</h3>
<p>Fragmented IP (Internet Protocol) packet type. It is used for inner packet only, and may or maynot have layer 4 packet.</p>

<p>Packet format (inner only): &lt;'ether type'=0x0800 | 'version'=4, 'MF'=1&gt; or, &lt;'ether type'=0x0800 | 'version'=4, 'frag_offset'!=0&gt; or, &lt;'ether type'=0x86DD | 'version'=6, 'next header'=44&gt;</p>
<p>Definition at line <b>635</b> of file <b>rte_mbuf_ptype.h</b>.</p> <h3>#define RTE_PTYPE_INNER_L4_SCTP 0x04000000</h3>
<p>SCTP (Stream Control Transmission Protocol) packet type. It is used for inner packet only.</p>

<p>Packet format (inner only): &lt;'ether type'=0x0800 | 'version'=4, 'protocol'=132, 'MF'=0, 'frag_offset'=0&gt; or, &lt;'ether type'=0x86DD | 'version'=6, 'next header'=132&gt;</p>
<p>Definition at line <b>647</b> of file <b>rte_mbuf_ptype.h</b>.</p> <h3>#define RTE_PTYPE_INNER_L4_ICMP 0x05000000</h3>
<p>ICMP (Internet Control Message Protocol) packet type. It is used for inner packet only.</p>

<p>Packet format (inner only): &lt;'ether type'=0x0800 | 'version'=4, 'protocol'=1, 'MF'=0, 'frag_offset'=0&gt; or, &lt;'ether type'=0x86DD | 'version'=6, 'next header'=1&gt;</p>
<p>Definition at line <b>659</b> of file <b>rte_mbuf_ptype.h</b>.</p> <h3>#define RTE_PTYPE_INNER_L4_NONFRAG 0x06000000</h3>
<p>Non-fragmented IP (Internet Protocol) packet type. It is used for inner packet only, and may or maynot have other unknown layer 4 packet types.</p>

<p>Packet format (inner only): &lt;'ether type'=0x0800 | 'version'=4, 'protocol'!=[1|6|17|50|132], 'MF'=0, 'frag_offset'=0&gt; or, &lt;'ether type'=0x86DD | 'version'=6, 'next header'!=[1|6|17|44|50|132]&gt;</p>
<p>Definition at line <b>672</b> of file <b>rte_mbuf_ptype.h</b>.</p> <h3>#define RTE_PTYPE_INNER_L4_ESP 0x08000000</h3>
<p>ESP (IP Encapsulating Security Payload) transport packet type. It is used for inner packet only.</p>

<p>Packet format (inner only): &lt;'ether type'=0x0800 | 'version'=4, 'protocol'=50, 'MF'=0, 'frag_offset'=0&gt; or, &lt;'ether type'=0x86DD | 'version'=6, 'next header'=50&gt;</p>
<p>Definition at line <b>684</b> of file <b>rte_mbuf_ptype.h</b>.</p> <h3>#define RTE_PTYPE_INNER_L4_MASK 0x0f000000</h3>
<p>Mask of inner layer 4 packet types.</p>
<p>Definition at line <b>688</b> of file <b>rte_mbuf_ptype.h</b>.</p> <h3>#define RTE_PTYPE_ALL_MASK 0x0fffffff</h3>
<p>All valid layer masks.</p>
<p>Definition at line <b>692</b> of file <b>rte_mbuf_ptype.h</b>.</p> <h3>#define RTE_ETH_IS_IPV4_HDR( ptype)</h3>
<p><b>Value:</b></p>
<pre>((ptype) &amp; RTE_PTYPE_L3_IPV4)</pre>

<p>Check if the (outer) L3 header is IPv4. To avoid comparing IPv4 types one by one, bit 4 is selected to be used for IPv4 only. Then checking bit 4 can determine if it is an IPV4 packet.</p>
<p>Definition at line <b>699</b> of file <b>rte_mbuf_ptype.h</b>.</p> <h3>#define RTE_ETH_IS_IPV6_HDR( ptype)</h3>
<p><b>Value:</b></p>
<pre>((ptype) &amp; RTE_PTYPE_L3_IPV6)</pre>

<p>Check if the (outer) L3 header is IPv6. To avoid comparing IPv6 types one by one, bit 6 is selected to be used for IPv6 only. Then checking bit 6 can determine if it is an IPV6 packet.</p>
<p>Definition at line <b>706</b> of file <b>rte_mbuf_ptype.h</b>.</p> <h2>Function Documentation</h2> <h3>const char * rte_get_ptype_l2_name (uint32_t ptype)</h3>
<p>Get the name of the l2 packet type</p>

<p><b>Parameters</b></p>
<p><i>ptype</i> The packet type value.</p>
<p><b>Returns</b></p>
<p>A non-null string describing the packet type.</p> <h3>const char * rte_get_ptype_l3_name (uint32_t ptype)</h3>
<p>Get the name of the l3 packet type</p>

<p><b>Parameters</b></p>
<p><i>ptype</i> The packet type value.</p>
<p><b>Returns</b></p>
<p>A non-null string describing the packet type.</p> <h3>const char * rte_get_ptype_l4_name (uint32_t ptype)</h3>
<p>Get the name of the l4 packet type</p>

<p><b>Parameters</b></p>
<p><i>ptype</i> The packet type value.</p>
<p><b>Returns</b></p>
<p>A non-null string describing the packet type.</p> <h3>const char * rte_get_ptype_tunnel_name (uint32_t ptype)</h3>
<p>Get the name of the tunnel packet type</p>

<p><b>Parameters</b></p>
<p><i>ptype</i> The packet type value.</p>
<p><b>Returns</b></p>
<p>A non-null string describing the packet type.</p> <h3>const char * rte_get_ptype_inner_l2_name (uint32_t ptype)</h3>
<p>Get the name of the inner_l2 packet type</p>

<p><b>Parameters</b></p>
<p><i>ptype</i> The packet type value.</p>
<p><b>Returns</b></p>
<p>A non-null string describing the packet type.</p> <h3>const char * rte_get_ptype_inner_l3_name (uint32_t ptype)</h3>
<p>Get the name of the inner_l3 packet type</p>

<p><b>Parameters</b></p>
<p><i>ptype</i> The packet type value.</p>
<p><b>Returns</b></p>
<p>A non-null string describing the packet type.</p> <h3>const char * rte_get_ptype_inner_l4_name (uint32_t ptype)</h3>
<p>Get the name of the inner_l4 packet type</p>

<p><b>Parameters</b></p>
<p><i>ptype</i> The packet type value.</p>
<p><b>Returns</b></p>
<p>A non-null string describing the packet type.</p> <h3>int rte_get_ptype_name (uint32_t ptype, char * buf, size_t buflen)</h3>
<p>Write the packet type name into the buffer</p>

<p><b>Parameters</b></p>
<p><i>ptype</i> The packet type value.
<br/>
<i>buf</i> The buffer where the string is written.
<br/>
<i>buflen</i> The length of the buffer.</p>
<p><b>Returns</b></p> <ul> <li>0 on success</li> <li>(-1) if the buffer is too small</li>
</ul> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

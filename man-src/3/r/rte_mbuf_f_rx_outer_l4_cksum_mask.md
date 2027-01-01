---
title: "RTE_MBUF_F_RX_OUTER_L4_CKSUM_MASK(3)"
name: "rte_mbuf_f_rx_outer_l4_cksum_mask"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_mbuf_f_rx_outer_l4_cksum_mask/"
description: "rte_mbuf_core.h"
---

<p>rte_mbuf_core.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdalign.h&gt;
#include &lt;stdint.h&gt;
#include &lt;rte_byteorder.h&gt;
#include &lt;rte_stdatomic.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_mbuf_sched struct rte_mbuf struct rte_mbuf_ext_shared_info</p><h3>Macros</h3><pre><code>#define RTE_MBUF_F_RX_VLAN (1ULL &lt;&lt; 0)
#define RTE_MBUF_F_RX_RSS_HASH (1ULL &lt;&lt; 1)
#define RTE_MBUF_F_RX_FDIR (1ULL &lt;&lt; 2)
#define RTE_MBUF_F_RX_OUTER_IP_CKSUM_BAD (1ULL &lt;&lt; 5)
#define RTE_MBUF_F_RX_VLAN_STRIPPED (1ULL &lt;&lt; 6)
#define RTE_MBUF_F_RX_IP_CKSUM_MASK ((1ULL &lt;&lt; 4) | (1ULL &lt;&lt; 7))
#define RTE_MBUF_F_RX_L4_CKSUM_MASK ((1ULL &lt;&lt; 3) | (1ULL &lt;&lt; 8))
#define RTE_MBUF_F_RX_IEEE1588_PTP (1ULL &lt;&lt; 9)
#define RTE_MBUF_F_RX_IEEE1588_TMST (1ULL &lt;&lt; 10)
#define RTE_MBUF_F_RX_FDIR_ID (1ULL &lt;&lt; 13)
#define RTE_MBUF_F_RX_FDIR_FLX (1ULL &lt;&lt; 14)
#define RTE_MBUF_F_RX_QINQ_STRIPPED (1ULL &lt;&lt; 15)
#define RTE_MBUF_F_RX_LRO (1ULL &lt;&lt; 16)
#define RTE_MBUF_F_RX_SEC_OFFLOAD (1ULL &lt;&lt; 18)
#define RTE_MBUF_F_RX_SEC_OFFLOAD_FAILED (1ULL &lt;&lt; 19)
#define RTE_MBUF_F_RX_QINQ (1ULL &lt;&lt; 20)
#define RTE_MBUF_F_RX_OUTER_L4_CKSUM_MASK ((1ULL &lt;&lt; 21) | (1ULL &lt;&lt; 22))
#define RTE_MBUF_F_TX_OUTER_UDP_CKSUM (1ULL &lt;&lt; 41)
#define RTE_MBUF_F_TX_UDP_SEG (1ULL &lt;&lt; 42)
#define RTE_MBUF_F_TX_SEC_OFFLOAD (1ULL &lt;&lt; 43)
#define RTE_MBUF_F_TX_MACSEC (1ULL &lt;&lt; 44)
#define RTE_MBUF_F_TX_TUNNEL_VXLAN (0x1ULL &lt;&lt; 45)
#define RTE_MBUF_F_TX_TUNNEL_MPLSINUDP (0x5ULL &lt;&lt; 45)
#define RTE_MBUF_F_TX_TUNNEL_IP (0xDULL &lt;&lt; 45)
#define RTE_MBUF_F_TX_TUNNEL_UDP (0xEULL &lt;&lt; 45)
#define RTE_MBUF_F_TX_QINQ (1ULL &lt;&lt; 49)
#define RTE_MBUF_F_TX_TCP_SEG (1ULL &lt;&lt; 50)
#define RTE_MBUF_F_TX_IEEE1588_TMST (1ULL &lt;&lt; 51)
#define RTE_MBUF_F_TX_L4_NO_CKSUM (0ULL &lt;&lt; 52)
#define RTE_MBUF_F_TX_TCP_CKSUM (1ULL &lt;&lt; 52)
#define RTE_MBUF_F_TX_SCTP_CKSUM (2ULL &lt;&lt; 52)
#define RTE_MBUF_F_TX_UDP_CKSUM (3ULL &lt;&lt; 52)
#define RTE_MBUF_F_TX_L4_MASK (3ULL &lt;&lt; 52)
#define RTE_MBUF_F_TX_IP_CKSUM (1ULL &lt;&lt; 54)
#define RTE_MBUF_F_TX_IPV4 (1ULL &lt;&lt; 55)
#define RTE_MBUF_F_TX_IPV6 (1ULL &lt;&lt; 56)
#define RTE_MBUF_F_TX_VLAN (1ULL &lt;&lt; 57)
#define RTE_MBUF_F_TX_OUTER_IP_CKSUM (1ULL &lt;&lt; 58)
#define RTE_MBUF_F_TX_OUTER_IPV4 (1ULL &lt;&lt; 59)
#define RTE_MBUF_F_TX_OUTER_IPV6 (1ULL &lt;&lt; 60)
#define RTE_MBUF_F_TX_OFFLOAD_MASK
#define RTE_MBUF_F_EXTERNAL (1ULL &lt;&lt; 61)
#define RTE_MBUF_F_INDIRECT (1ULL &lt;&lt; 62)
#define RTE_MBUF_PRIV_ALIGN 8
#define RTE_MBUF_DEFAULT_DATAROOM 2048
#define RTE_MBUF_MAX_NB_SEGS UINT16_MAX
#define RTE_MBUF_CLONED(mb)
#define RTE_MBUF_HAS_EXTBUF(mb)
#define RTE_MBUF_DIRECT(mb)
#define RTE_MBUF_PORT_INVALID UINT16_MAX
#define MBUF_INVALID_PORT RTE_MBUF_PORT_INVALID
#define rte_pktmbuf_mtod_offset(m, t, o)
#define rte_pktmbuf_mtod(m, t)
#define rte_pktmbuf_iova_offset(m, o)
#define rte_pktmbuf_iova(m)</code></pre><h3>Typedefs</h3><pre><code>typedef void(* rte_mbuf_extbuf_free_callback_t) (void *addr, void *opaque)</code></pre><h3>Enumerations</h3><p>enum</p><h2>Detailed Description</h2>
<p>This file contains definition of RTE mbuf structure itself, packet offload flags and some related macros. For majority of DPDK entities, it is not recommended to include this file directly, use include &lt;<b>rte_mbuf.h</b>&gt; instead.</p>

<p>New fields and flags should fit in the &quot;dynamic space&quot;.</p>
<p>Definition in file <b>rte_mbuf_core.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_MBUF_F_RX_VLAN (1ULL &lt;&lt; 0)</h3>
<p>The RX packet is a 802.1q VLAN packet, and the tci has been saved in mbuf-&gt;vlan_tci. If the flag RTE_MBUF_F_RX_VLAN_STRIPPED is also present, the VLAN header has been stripped from mbuf data, else it is still present.</p>
<p>Definition at line <b>51</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>#define RTE_MBUF_F_RX_RSS_HASH (1ULL &lt;&lt; 1)</h3>
<p>RX packet with RSS hash result.</p>
<p>Definition at line <b>54</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>#define RTE_MBUF_F_RX_FDIR (1ULL &lt;&lt; 2)</h3>
<p>RX packet with FDIR match indicate.</p>
<p>Definition at line <b>57</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>#define RTE_MBUF_F_RX_OUTER_IP_CKSUM_BAD (1ULL &lt;&lt; 5)</h3>
<p>This flag is set when the outermost IP header checksum is detected as wrong by the hardware.</p>
<p>Definition at line <b>63</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>#define RTE_MBUF_F_RX_VLAN_STRIPPED (1ULL &lt;&lt; 6)</h3>
<p>A vlan has been stripped by the hardware and its tci is saved in mbuf-&gt;vlan_tci. This can only happen if vlan stripping is enabled in the RX configuration of the PMD. When RTE_MBUF_F_RX_VLAN_STRIPPED is set, RTE_MBUF_F_RX_VLAN must also be set.</p>
<p>Definition at line <b>71</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>#define RTE_MBUF_F_RX_IP_CKSUM_MASK ((1ULL &lt;&lt; 4) | (1ULL &lt;&lt; 7))</h3>
<p>Mask of bits used to determine the status of RX IP checksum.</p>
<ul> <li>RTE_MBUF_F_RX_IP_CKSUM_UNKNOWN: no information about the RX IP checksum</li> <li>RTE_MBUF_F_RX_IP_CKSUM_BAD: the IP checksum in the packet is wrong</li> <li>RTE_MBUF_F_RX_IP_CKSUM_GOOD: the IP checksum in the packet is valid</li> <li>RTE_MBUF_F_RX_IP_CKSUM_NONE: the IP checksum is not correct in the packet data, but the integrity of the IP header is verified.</li>
</ul>
<p>Definition at line <b>81</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>#define RTE_MBUF_F_RX_L4_CKSUM_MASK ((1ULL &lt;&lt; 3) | (1ULL &lt;&lt; 8))</h3>
<p>Mask of bits used to determine the status of RX L4 checksum.</p>
<ul> <li>RTE_MBUF_F_RX_L4_CKSUM_UNKNOWN: no information about the RX L4 checksum</li> <li>RTE_MBUF_F_RX_L4_CKSUM_BAD: the L4 checksum in the packet is wrong</li> <li>RTE_MBUF_F_RX_L4_CKSUM_GOOD: the L4 checksum in the packet is valid</li> <li>RTE_MBUF_F_RX_L4_CKSUM_NONE: the L4 checksum is not correct in the packet data, but the integrity of the L4 data is verified.</li>
</ul>
<p>Definition at line <b>96</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>#define RTE_MBUF_F_RX_IEEE1588_PTP (1ULL &lt;&lt; 9)</h3>
<p>RX IEEE1588 L2 Ethernet PT Packet.</p>
<p>Definition at line <b>104</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>#define RTE_MBUF_F_RX_IEEE1588_TMST (1ULL &lt;&lt; 10)</h3>
<p>RX IEEE1588 L2/L4 timestamped packet.</p>
<p>Definition at line <b>107</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>#define RTE_MBUF_F_RX_FDIR_ID (1ULL &lt;&lt; 13)</h3>
<p>FD id reported if FDIR match.</p>
<p>Definition at line <b>110</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>#define RTE_MBUF_F_RX_FDIR_FLX (1ULL &lt;&lt; 14)</h3>
<p>Flexible bytes reported if FDIR match.</p>
<p>Definition at line <b>113</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>#define RTE_MBUF_F_RX_QINQ_STRIPPED (1ULL &lt;&lt; 15)</h3>
<p>The outer VLAN has been stripped by the hardware and its TCI is saved in mbuf-&gt;vlan_tci_outer. This can only happen if VLAN stripping is enabled in the Rx configuration of the PMD. When RTE_MBUF_F_RX_QINQ_STRIPPED is set, the flags RTE_MBUF_F_RX_VLAN and RTE_MBUF_F_RX_QINQ must also be set.</p>

<ul> <li>If both RTE_MBUF_F_RX_QINQ_STRIPPED and RTE_MBUF_F_RX_VLAN_STRIPPED are set, the 2 VLANs have been stripped by the hardware and their TCIs are saved in mbuf-&gt;vlan_tci (inner) and mbuf-&gt;vlan_tci_outer (outer).</li> <li>If RTE_MBUF_F_RX_QINQ_STRIPPED is set and RTE_MBUF_F_RX_VLAN_STRIPPED is unset, only the outer VLAN is removed from packet data, but both tci are saved in mbuf-&gt;vlan_tci (inner) and mbuf-&gt;vlan_tci_outer (outer).</li>
</ul>
<p>Definition at line <b>130</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>#define RTE_MBUF_F_RX_LRO (1ULL &lt;&lt; 16)</h3>
<p>When packets are coalesced by a hardware or virtual driver, this flag can be set in the RX mbuf, meaning that the m-&gt;tso_segsz field is valid and is set to the segment size of original packets.</p>
<p>Definition at line <b>137</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>#define RTE_MBUF_F_RX_SEC_OFFLOAD (1ULL &lt;&lt; 18)</h3>
<p>Indicate that security offload processing was applied on the RX packet.</p>
<p>Definition at line <b>144</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>#define RTE_MBUF_F_RX_SEC_OFFLOAD_FAILED (1ULL &lt;&lt; 19)</h3>
<p>Indicate that security offload processing failed on the RX packet.</p>
<p>Definition at line <b>149</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>#define RTE_MBUF_F_RX_QINQ (1ULL &lt;&lt; 20)</h3>
<p>The RX packet is a double VLAN, and the outer tci has been saved in mbuf-&gt;vlan_tci_outer. If this flag is set, RTE_MBUF_F_RX_VLAN must also be set and the inner tci is saved in mbuf-&gt;vlan_tci. If the flag RTE_MBUF_F_RX_QINQ_STRIPPED is also present, both VLANs headers have been stripped from mbuf data, else they are still present.</p>
<p>Definition at line <b>159</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>#define RTE_MBUF_F_RX_OUTER_L4_CKSUM_MASK ((1ULL &lt;&lt; 21) | (1ULL &lt;&lt; 22))</h3>
<p>Mask of bits used to determine the status of outer RX L4 checksum.</p>
<ul> <li>RTE_MBUF_F_RX_OUTER_L4_CKSUM_UNKNOWN: no info about the outer RX L4 checksum</li> <li>RTE_MBUF_F_RX_OUTER_L4_CKSUM_BAD: the outer L4 checksum in the packet is wrong</li> <li>RTE_MBUF_F_RX_OUTER_L4_CKSUM_GOOD: the outer L4 checksum in the packet is valid</li> <li>RTE_MBUF_F_RX_OUTER_L4_CKSUM_INVALID: invalid outer L4 checksum state.</li>
</ul>
<p>The detection of RTE_MBUF_F_RX_OUTER_L4_CKSUM_GOOD shall be based on the given HW capability, At minimum, the PMD should support RTE_MBUF_F_RX_OUTER_L4_CKSUM_UNKNOWN and RTE_MBUF_F_RX_OUTER_L4_CKSUM_BAD states if the RTE_ETH_RX_OFFLOAD_OUTER_UDP_CKSUM offload is available.</p>
<p>Definition at line <b>176</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>#define RTE_MBUF_F_TX_OUTER_UDP_CKSUM (1ULL &lt;&lt; 41)</h3>
<p>Outer UDP checksum offload flag. This flag is used for enabling outer UDP checksum in PMD. To use outer UDP checksum, the user needs to 1) Enable the following in mbuf, a) Fill outer_l2_len and outer_l3_len in mbuf. b) Set the RTE_MBUF_F_TX_OUTER_UDP_CKSUM flag. c) Set the RTE_MBUF_F_TX_OUTER_IPV4 or RTE_MBUF_F_TX_OUTER_IPV6 flag. 2) Configure RTE_ETH_TX_OFFLOAD_OUTER_UDP_CKSUM offload flag.</p>
<p>Definition at line <b>207</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>#define RTE_MBUF_F_TX_UDP_SEG (1ULL &lt;&lt; 42)</h3>
<p>UDP Fragmentation Offload flag. This flag is used for enabling UDP fragmentation in SW or in HW. When use UFO, mbuf-&gt;tso_segsz is used to store the MSS of UDP fragments.</p>
<p>Definition at line <b>214</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>#define RTE_MBUF_F_TX_SEC_OFFLOAD (1ULL &lt;&lt; 43)</h3>
<p>Request security offload processing on the TX packet. To use Tx security offload, the user needs to fill l2_len in mbuf indicating L2 header size and where L3 header starts. Similarly, l3_len should also be filled along with ol_flags reflecting current L3 type.</p>
<p>Definition at line <b>222</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>#define RTE_MBUF_F_TX_MACSEC (1ULL &lt;&lt; 44)</h3>
<p>Offload the MACsec. This flag must be set by the application to enable this offload feature for a packet to be transmitted.</p>
<p>Definition at line <b>228</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>#define RTE_MBUF_F_TX_TUNNEL_VXLAN (0x1ULL &lt;&lt; 45)</h3>
<p>Bits 45:48 used for the tunnel type. The tunnel type must be specified for TSO or checksum on the inner part of tunnel packets. These flags can be used with RTE_MBUF_F_TX_TCP_SEG for TSO, or RTE_MBUF_F_TX_xxx_CKSUM. The mbuf fields for inner and outer header lengths are required: outer_l2_len, outer_l3_len, l2_len, l3_len, l4_len and tso_segsz for TSO.</p>
<p>Definition at line <b>239</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>#define RTE_MBUF_F_TX_TUNNEL_MPLSINUDP (0x5ULL &lt;&lt; 45)</h3>
<p>TX packet with MPLS-in-UDP RFC 7510 header.</p>
<p>Definition at line <b>244</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>#define RTE_MBUF_F_TX_TUNNEL_IP (0xDULL &lt;&lt; 45)</h3>
<p>Generic IP encapsulated tunnel type, used for TSO and checksum offload. It can be used for tunnels which are not standards or listed above. It is preferred to use specific tunnel flags like RTE_MBUF_F_TX_TUNNEL_GRE or RTE_MBUF_F_TX_TUNNEL_IPIP if possible. The ethdev must be configured with RTE_ETH_TX_OFFLOAD_IP_TNL_TSO. Outer and inner checksums are done according to the existing flags like RTE_MBUF_F_TX_xxx_CKSUM. Specific tunnel headers that contain payload length, sequence id or checksum are not expected to be updated.</p>
<p>Definition at line <b>259</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>#define RTE_MBUF_F_TX_TUNNEL_UDP (0xEULL &lt;&lt; 45)</h3>
<p>Generic UDP encapsulated tunnel type, used for TSO and checksum offload. UDP tunnel type implies outer IP layer. It can be used for tunnels which are not standards or listed above. It is preferred to use specific tunnel flags like RTE_MBUF_F_TX_TUNNEL_VXLAN if possible. The ethdev must be configured with RTE_ETH_TX_OFFLOAD_UDP_TNL_TSO. Outer and inner checksums are done according to the existing flags like RTE_MBUF_F_TX_xxx_CKSUM. Specific tunnel headers that contain payload length, sequence id or checksum are not expected to be updated.</p>
<p>Definition at line <b>272</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>#define RTE_MBUF_F_TX_QINQ (1ULL &lt;&lt; 49)</h3>
<p>Double VLAN insertion (QinQ) request to driver, driver may offload the insertion based on device capability. mbuf 'vlan_tci' &amp; 'vlan_tci_outer' must be valid when this flag is set.</p>
<p>Definition at line <b>281</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>#define RTE_MBUF_F_TX_TCP_SEG (1ULL &lt;&lt; 50)</h3>
<p>TCP segmentation offload. To enable this offload feature for a packet to be transmitted on hardware supporting TSO:</p>
<ul> <li>set the RTE_MBUF_F_TX_TCP_SEG flag in mbuf-&gt;ol_flags (this flag implies RTE_MBUF_F_TX_TCP_CKSUM)</li> <li>set the flag RTE_MBUF_F_TX_IPV4 or RTE_MBUF_F_TX_IPV6</li> <li>if it's IPv4, set the RTE_MBUF_F_TX_IP_CKSUM flag</li> <li>fill the mbuf offload information: l2_len, l3_len, l4_len, tso_segsz</li>
</ul>
<p>Definition at line <b>292</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>#define RTE_MBUF_F_TX_IEEE1588_TMST (1ULL &lt;&lt; 51)</h3>
<p>TX IEEE1588 packet to timestamp.</p>
<p>Definition at line <b>295</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>#define RTE_MBUF_F_TX_L4_NO_CKSUM (0ULL &lt;&lt; 52)</h3>
<p>Disable L4 cksum of TX pkt.</p>
<p>Definition at line <b>308</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>#define RTE_MBUF_F_TX_TCP_CKSUM (1ULL &lt;&lt; 52)</h3>
<p>TCP cksum of TX pkt. computed by NIC.</p>
<p>Definition at line <b>311</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>#define RTE_MBUF_F_TX_SCTP_CKSUM (2ULL &lt;&lt; 52)</h3>
<p>SCTP cksum of TX pkt. computed by NIC.</p>
<p>Definition at line <b>314</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>#define RTE_MBUF_F_TX_UDP_CKSUM (3ULL &lt;&lt; 52)</h3>
<p>UDP cksum of TX pkt. computed by NIC.</p>
<p>Definition at line <b>317</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>#define RTE_MBUF_F_TX_L4_MASK (3ULL &lt;&lt; 52)</h3>
<p>Mask for L4 cksum offload request.</p>
<p>Definition at line <b>320</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>#define RTE_MBUF_F_TX_IP_CKSUM (1ULL &lt;&lt; 54)</h3>
<p>Offload the IP checksum in the hardware. The flag RTE_MBUF_F_TX_IPV4 should also be set by the application, although a PMD will only check RTE_MBUF_F_TX_IP_CKSUM.</p>
<dl> 
<dt>•</dt> 
<dd>fill the mbuf offload information: l2_len, l3_len</dd>
</dl>
<p>Definition at line <b>328</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>#define RTE_MBUF_F_TX_IPV4 (1ULL &lt;&lt; 55)</h3>
<p>Packet is IPv4. This flag must be set when using any offload feature (TSO, L3 or L4 checksum) to tell the NIC that the packet is an IPv4 packet. If the packet is a tunneled packet, this flag is related to the inner headers.</p>
<p>Definition at line <b>336</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>#define RTE_MBUF_F_TX_IPV6 (1ULL &lt;&lt; 56)</h3>
<p>Packet is IPv6. This flag must be set when using an offload feature (TSO or L4 checksum) to tell the NIC that the packet is an IPv6 packet. If the packet is a tunneled packet, this flag is related to the inner headers.</p>
<p>Definition at line <b>344</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>#define RTE_MBUF_F_TX_VLAN (1ULL &lt;&lt; 57)</h3>
<p>VLAN tag insertion request to driver, driver may offload the insertion based on the device capability. mbuf 'vlan_tci' field must be valid when this flag is set.</p>
<p>Definition at line <b>351</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>#define RTE_MBUF_F_TX_OUTER_IP_CKSUM (1ULL &lt;&lt; 58)</h3>
<p>Offload the IP checksum of an external header in the hardware. The flag RTE_MBUF_F_TX_OUTER_IPV4 should also be set by the application, although a PMD will only check RTE_MBUF_F_TX_OUTER_IP_CKSUM.</p>
<dl> 
<dt>•</dt> 
<dd>fill the mbuf offload information: outer_l2_len, outer_l3_len</dd>
</dl>
<p>Definition at line <b>359</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>#define RTE_MBUF_F_TX_OUTER_IPV4 (1ULL &lt;&lt; 59)</h3>
<p>Packet outer header is IPv4. This flag must be set when using any outer offload feature (L3 or L4 checksum) to tell the NIC that the outer header of the tunneled packet is an IPv4 packet.</p>
<p>Definition at line <b>366</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>#define RTE_MBUF_F_TX_OUTER_IPV6 (1ULL &lt;&lt; 60)</h3>
<p>Packet outer header is IPv6. This flag must be set when using any outer offload feature (L4 checksum) to tell the NIC that the outer header of the tunneled packet is an IPv6 packet.</p>
<p>Definition at line <b>373</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>#define RTE_MBUF_F_TX_OFFLOAD_MASK</h3>
<p><b>Value:</b></p>
<pre>        (    \
        RTE_MBUF_F_TX_OUTER_IPV6 |   \
        RTE_MBUF_F_TX_OUTER_IPV4 |   \
        RTE_MBUF_F_TX_OUTER_IP_CKSUM |  \
        RTE_MBUF_F_TX_VLAN |        \
        RTE_MBUF_F_TX_IPV6 |         \
        RTE_MBUF_F_TX_IPV4 |         \
        RTE_MBUF_F_TX_IP_CKSUM |        \
        RTE_MBUF_F_TX_L4_MASK |         \
        RTE_MBUF_F_TX_IEEE1588_TMST |    \
        RTE_MBUF_F_TX_TCP_SEG |         \
        RTE_MBUF_F_TX_QINQ |        \
        RTE_MBUF_F_TX_TUNNEL_MASK |  \
        RTE_MBUF_F_TX_MACSEC |       \
        RTE_MBUF_F_TX_SEC_OFFLOAD |  \
        RTE_MBUF_F_TX_UDP_SEG |  \
        RTE_MBUF_F_TX_OUTER_UDP_CKSUM)</pre>

<p>Bitmask of all supported packet Tx offload features flags, which can be set for packet.</p>
<p>Definition at line <b>379</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>#define RTE_MBUF_F_EXTERNAL (1ULL &lt;&lt; 61)</h3>
<p>Mbuf having an external buffer attached. shinfo in mbuf must be filled.</p>
<p>Definition at line <b>400</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>#define RTE_MBUF_F_INDIRECT (1ULL &lt;&lt; 62)</h3>
<p>Indirect attached mbuf</p>
<p>Definition at line <b>402</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>#define RTE_MBUF_PRIV_ALIGN 8</h3>
<p>Alignment constraint of mbuf private area.</p>
<p>Definition at line <b>405</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>#define RTE_MBUF_DEFAULT_DATAROOM 2048</h3>
<p>Some NICs need at least 2KB buffer to RX standard Ethernet frame without splitting it into multiple segments. So, for mbufs that planned to be involved into RX/TX, the recommended minimal buffer length is 2KB + RTE_PKTMBUF_HEADROOM.</p>
<p>Definition at line <b>413</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>#define RTE_MBUF_MAX_NB_SEGS UINT16_MAX</h3>
<p>Maximum number of nb_segs allowed.</p>
<p>Definition at line <b>706</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>#define RTE_MBUF_CLONED( mb)</h3>
<p><b>Value:</b></p>
<pre>((mb)-&gt;ol_flags &amp; RTE_MBUF_F_INDIRECT)</pre>

<p>Returns TRUE if given mbuf is cloned by mbuf indirection, or FALSE otherwise.</p>

<p>If a mbuf has its data in another mbuf and references it by mbuf indirection, this mbuf can be defined as a cloned mbuf.</p>
<p>Definition at line <b>715</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>#define RTE_MBUF_HAS_EXTBUF( mb)</h3>
<p><b>Value:</b></p>
<pre>((mb)-&gt;ol_flags &amp; RTE_MBUF_F_EXTERNAL)</pre>

<p>Returns TRUE if given mbuf has an external buffer, or FALSE otherwise.</p>

<p>External buffer is a user-provided anonymous buffer.</p>
<p>Definition at line <b>722</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>#define RTE_MBUF_DIRECT( mb)</h3>
<p><b>Value:</b></p>
<pre>    !(((const char *)(&amp;(mb)-&gt;ol_flags))[MSB_OFFSET /* 7 or 0, depending on endianness */] &amp; \
    (char)((RTE_MBUF_F_INDIRECT | RTE_MBUF_F_EXTERNAL) &gt;&gt; (7 * CHAR_BIT)) /* 0x60 */)</pre>

<p>Returns TRUE if given mbuf is direct, or FALSE otherwise.</p>

<p>If a mbuf embeds its own data after the <b>rte_mbuf</b> structure, this mbuf can be defined as a direct mbuf.</p>

<p>Note: Macro optimized for code size.</p>

<p>The plain macro would be:</p>

<pre>#define RTE_MBUF_DIRECT(mb) \
    (!((mb)-&gt;ol_flags &amp; (RTE_MBUF_F_INDIRECT | RTE_MBUF_F_EXTERNAL)))
</pre>
<p>The flags RTE_MBUF_F_INDIRECT and RTE_MBUF_F_EXTERNAL are both in the MSB (most significant byte) of the 64-bit ol_flags field, so we only compare this one byte instead of all 64 bits.</p>

<p>E.g., GCC version 16.0.0 20251019 (experimental) generates the following code for x86-64.</p>

<p>With the plain macro, 17 bytes of instructions:</p>

<pre>movabs rax,0x6000000000000000       // 10 bytes
and    rax,QWORD PTR [rdi+0x18]     // 4 bytes
sete   al                           // 3 bytes
</pre>
<p> <br/> With this optimized macro, only 7 bytes of instructions:</p>

<pre>test   BYTE PTR [rdi+0x1f],0x60     // 4 bytes
sete   al                           // 3 bytes
</pre>
<p>Definition at line <b>757</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>#define RTE_MBUF_PORT_INVALID UINT16_MAX</h3>
<p>Uninitialized or unspecified port.</p>
<p>Definition at line <b>774</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>#define MBUF_INVALID_PORT <b>RTE_MBUF_PORT_INVALID</b></h3>
<p>For backwards compatibility.</p>
<p>Definition at line <b>776</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>#define rte_pktmbuf_mtod_offset( m, t, o)</h3>
<p><b>Value:</b></p>
<pre>    ((t)(void *)((char *)(m)-&gt;buf_addr + (m)-&gt;data_off + (o)))</pre>

<p>A macro that points to an offset into the data in the mbuf.</p>

<p>The returned pointer is cast to type t. Before using this function, the user must ensure that the first segment is large enough to accommodate its data.</p>

<p><b>Parameters</b></p>
<p><i>m</i> The packet mbuf.
<br/>
<i>o</i> The offset into the mbuf data.
<br/>
<i>t</i> The type to cast the result into.</p>
<p>Definition at line <b>792</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>#define rte_pktmbuf_mtod( m, t)</h3>
<p><b>Value:</b></p>
<pre>rte_pktmbuf_mtod_offset(m, t, 0)</pre>

<p>A macro that points to the start of the data in the mbuf.</p>

<p>The returned pointer is cast to type t. Before using this function, the user must ensure that the first segment is large enough to accommodate its data.</p>

<p><b>Parameters</b></p>
<p><i>m</i> The packet mbuf.
<br/>
<i>t</i> The type to cast the result into.</p>
<p>Definition at line <b>807</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>#define rte_pktmbuf_iova_offset( m, o)</h3>
<p><b>Value:</b></p>
<pre>    (rte_iova_t)(rte_mbuf_iova_get(m) + (m)-&gt;data_off + (o))</pre>

<p>A macro that returns the IO address that points to an offset of the start of the data in the mbuf</p>

<p><b>Parameters</b></p>
<p><i>m</i> The packet mbuf.
<br/>
<i>o</i> The offset into the data to calculate address from.</p>
<p>Definition at line <b>818</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>#define rte_pktmbuf_iova( m)</h3>
<p><b>Value:</b></p>
<pre>rte_pktmbuf_iova_offset(m, 0)</pre>

<p>A macro that returns the IO address that points to the start of the data in the mbuf</p>

<p><b>Parameters</b></p>
<p><i>m</i> The packet mbuf.</p>
<p>Definition at line <b>828</b> of file <b>rte_mbuf_core.h</b>.</p> <h2>Typedef Documentation</h2> <h3><b>typedef</b> void(* rte_mbuf_extbuf_free_callback_t) (void *addr, void *opaque)</h3>
<p>Function typedef of callback to free externally attached buffer.</p>
<p>Definition at line <b>694</b> of file <b>rte_mbuf_core.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>anonymous enum</h3>
<p>enum for the tx_offload bit-fields lengths and offsets. defines the layout of <b>rte_mbuf</b> tx_offload field.</p>
<p>Definition at line <b>432</b> of file <b>rte_mbuf_core.h</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

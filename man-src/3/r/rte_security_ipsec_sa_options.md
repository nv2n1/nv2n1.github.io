---
title: "rte_security_ipsec_sa_options(3)"
name: "rte_security_ipsec_sa_options"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_security_ipsec_sa_options/"
description: "rte_security_ipsec_sa_options"
---

<p>rte_security_ipsec_sa_options</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_security.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t esn: 1 uint32_t udp_encap: 1 uint32_t copy_dscp: 1 uint32_t copy_flabel: 1 uint32_t copy_df: 1 uint32_t dec_ttl: 1 uint32_t ecn: 1 uint32_t stats: 1 uint32_t iv_gen_disable: 1 uint32_t tunnel_hdr_verify: 2 uint32_t udp_ports_verify: 1 uint32_t ip_csum_enable: 1 uint32_t l4_csum_enable: 1 uint32_t ip_reassembly_en: 1 uint32_t ingress_oop: 1</p><h2>Detailed Description</h2>
<p>IPsec Security Association option flags</p>
<p>Definition at line <b>111</b> of file <b>rte_security.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t esn</h3>
<p>Extended Sequence Numbers (ESN)</p>

<ul> <li>1: Use extended (64 bit) sequence numbers</li> <li>0: Use normal sequence numbers</li>
</ul>
<p>Definition at line <b>117</b> of file <b>rte_security.h</b>.</p> <h3>uint32_t udp_encap</h3>
<p>UDP encapsulation</p>

<ul> <li>1: Do UDP encapsulation/decapsulation so that IPSEC packets can traverse through NAT boxes.</li> <li>0: No UDP encapsulation</li>
</ul>
<p>Definition at line <b>125</b> of file <b>rte_security.h</b>.</p> <h3>uint32_t copy_dscp</h3>
<p>Copy DSCP bits</p>

<ul> <li>1: Copy IPv4 or IPv6 DSCP bits from inner IP header to the outer IP header in encapsulation, and vice versa in decapsulation.</li> <li>0: Do not change DSCP field.</li>
</ul>
<p>Definition at line <b>134</b> of file <b>rte_security.h</b>.</p> <h3>uint32_t copy_flabel</h3>
<p>Copy IPv6 Flow Label</p>

<ul> <li>1: Copy IPv6 flow label from inner IPv6 header to the outer IPv6 header.</li> <li>0: Outer header is not modified.</li>
</ul>
<p>Definition at line <b>142</b> of file <b>rte_security.h</b>.</p> <h3>uint32_t copy_df</h3>
<p>Copy IPv4 Don't Fragment bit</p>

<ul> <li>1: Copy the DF bit from the inner IPv4 header to the outer IPv4 header.</li> <li>0: Outer header is not modified.</li>
</ul>
<p>Definition at line <b>150</b> of file <b>rte_security.h</b>.</p> <h3>uint32_t dec_ttl</h3>
<p>Decrement inner packet Time To Live (TTL) field</p>

<ul> <li>1: In tunnel mode, decrement inner packet IPv4 TTL or IPv6 Hop Limit after tunnel decapsulation, or before tunnel encapsulation.</li> <li>0: Inner packet is not modified.</li>
</ul>
<p>Definition at line <b>159</b> of file <b>rte_security.h</b>.</p> <h3>uint32_t ecn</h3>
<p>Explicit Congestion Notification (ECN)</p>

<ul> <li>1: In tunnel mode, enable outer header ECN Field copied from inner header in tunnel encapsulation, or inner header ECN field construction in decapsulation.</li> <li>0: Inner/outer header are not modified.</li>
</ul>
<p>Definition at line <b>168</b> of file <b>rte_security.h</b>.</p> <h3>uint32_t stats</h3>
<p>Security statistics</p>

<ul> <li>1: Enable per session security statistics collection for this SA, if supported by the driver.</li> <li>0: Disable per session security statistics collection for this SA.</li>
</ul>
<p>Definition at line <b>176</b> of file <b>rte_security.h</b>.</p> <h3>uint32_t iv_gen_disable</h3>
<p>Disable IV generation in PMD</p>

<ul> <li>1: Disable IV generation in PMD. When disabled, IV provided in <b>rte_crypto_op</b> will be used by the PMD.</li> <li>0: Enable IV generation in PMD. When enabled, PMD generated random value would be used and application is not required to provide IV.</li>
</ul>
<p>Note: For inline cases, IV generation would always need to be handled by the PMD.</p>
<p>Definition at line <b>190</b> of file <b>rte_security.h</b>.</p> <h3>uint32_t tunnel_hdr_verify</h3>
<p>Verify tunnel header in inbound</p>
<ul> <li><b>RTE_SECURITY_IPSEC_TUNNEL_VERIFY_DST_ADDR</b><b>: Verify destination IP address.</b></li> <li>RTE_SECURITY_IPSEC_TUNNEL_VERIFY_SRC_DST_ADDR: Verify both source and destination IP addresses.</li>
</ul>
<p>Definition at line <b>199</b> of file <b>rte_security.h</b>.</p> <h3>uint32_t udp_ports_verify</h3>
<p>Verify UDP encapsulation ports in inbound</p>

<ul> <li>1: Match UDP source and destination ports</li> <li>0: Do not match UDP ports</li>
</ul>
<p>Definition at line <b>206</b> of file <b>rte_security.h</b>.</p> <h3>uint32_t ip_csum_enable</h3>
<p>Compute/verify inner packet IPv4 header checksum in tunnel mode</p>

<ul> <li>1: For outbound, compute inner packet IPv4 header checksum before tunnel encapsulation and for inbound, verify after tunnel decapsulation.</li> <li>0: Inner packet IP header checksum is not computed/verified.</li>
</ul>
<p>The checksum verification status would be set in mbuf using RTE_MBUF_F_RX_IP_CKSUM_xxx flags.</p>

<p>Inner IP checksum computation can also be enabled(per operation) by setting the flag RTE_MBUF_F_TX_IP_CKSUM in mbuf.</p>
<p>Definition at line <b>221</b> of file <b>rte_security.h</b>.</p> <h3>uint32_t l4_csum_enable</h3>
<p>Compute/verify inner packet L4 checksum in tunnel mode</p>

<ul> <li>1: For outbound, compute inner packet L4 checksum before tunnel encapsulation and for inbound, verify after tunnel decapsulation.</li> <li>0: Inner packet L4 checksum is not computed/verified.</li>
</ul>
<p>The checksum verification status would be set in mbuf using RTE_MBUF_F_RX_L4_CKSUM_xxx flags.</p>

<p>Inner L4 checksum computation can also be enabled(per operation) by setting the flags RTE_MBUF_F_TX_TCP_CKSUM or RTE_MBUF_F_TX_SCTP_CKSUM or RTE_MBUF_F_TX_UDP_CKSUM or RTE_MBUF_F_TX_L4_MASK in mbuf.</p>
<p>Definition at line <b>237</b> of file <b>rte_security.h</b>.</p> <h3>uint32_t ip_reassembly_en</h3>
<p>Enable IP reassembly on inline inbound packets.</p>

<ul> <li>1: Enable driver to try reassembly of encrypted IP packets for this SA, if supported by the driver. This feature will work only if user has successfully set IP reassembly config params using <b>rte_eth_ip_reassembly_conf_set()</b> for the inline Ethernet device. PMD need to register mbuf dynamic fields using rte_eth_ip_reassembly_dynfield_register() and security session creation would fail if dynfield is not registered successfully.</li> <li>0: Disable IP reassembly of packets (default).</li>
</ul>
<p>Definition at line <b>250</b> of file <b>rte_security.h</b>.</p> <h3>uint32_t ingress_oop</h3>
<p>Enable out of place processing on inline inbound packets.</p>

<ul> <li>1: Enable driver to perform Out-of-place(OOP) processing for this inline inbound SA if supported by driver. PMD need to register mbuf dynamic field using rte_security_oop_dynfield_register() and security session creation would fail if dynfield is not registered successfully.</li> <li>0: Disable OOP processing for this session (default).</li>
</ul>
<p>Definition at line <b>261</b> of file <b>rte_security.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

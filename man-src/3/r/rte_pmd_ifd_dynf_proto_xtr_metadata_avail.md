---
title: "rte_pmd_ifd_dynf_proto_xtr_metadata_avail(3)"
name: "rte_pmd_ifd_dynf_proto_xtr_metadata_avail"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_pmd_ifd_dynf_proto_xtr_metadata_avail/"
description: "rte_pmd_iavf.h"
---

<p>rte_pmd_iavf.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio.h&gt;
#include &lt;rte_compat.h&gt;
#include &lt;rte_mbuf.h&gt;
#include &lt;rte_mbuf_dyn.h&gt;</code></pre><h3>Data Structures</h3><p>union rte_pmd_ifd_proto_xtr_metadata</p><h3>Macros</h3><pre><code>#define RTE_PMD_IFD_DYNF_PROTO_XTR_METADATA(m)
#define RTE_IAVF_PKT_RX_DYNF_PROTO_XTR_VLAN (rte_pmd_ifd_dynflag_proto_xtr_vlan_mask)
#define RTE_IAVF_PKT_RX_DYNF_PROTO_XTR_IPV4 (rte_pmd_ifd_dynflag_proto_xtr_ipv4_mask)
#define RTE_IAVF_PKT_RX_DYNF_PROTO_XTR_IPV6 (rte_pmd_ifd_dynflag_proto_xtr_ipv6_mask)
#define RTE_IAVF_PKT_RX_DYNF_PROTO_XTR_IPV6_FLOW (rte_pmd_ifd_dynflag_proto_xtr_ipv6_flow_mask)
#define RTE_IAVF_PKT_RX_DYNF_PROTO_XTR_TCP (rte_pmd_ifd_dynflag_proto_xtr_tcp_mask)
#define RTE_IAVF_PKT_RX_DYNF_PROTO_XTR_IP_OFFSET (rte_pmd_ifd_dynflag_proto_xtr_ip_offset_mask)</code></pre><h3>Functions</h3><pre><code>__rte_experimental int rte_pmd_iavf_reinit (uint16_t port)
static __rte_experimental __rte_always_inline int rte_pmd_ifd_dynf_proto_xtr_metadata_avail (void)
static __rte_experimental __rte_always_inline uint32_t rte_pmd_ifd_dynf_proto_xtr_metadata_get (struct rte_mbuf *m)
static __rte_experimental void rte_pmd_ifd_dump_proto_xtr_metadata (struct rte_mbuf *m)</code></pre><h2>Detailed Description</h2>
<p>iavf PMD specific functions.</p>

<p><b>EXPERIMENTAL:</b> this API may change, or be removed, without prior notiavf</p>
<p>Definition in file <b>rte_pmd_iavf.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_PMD_IFD_DYNF_PROTO_XTR_METADATA( m)</h3>
<p><b>Value:</b></p>
<pre>    RTE_MBUF_DYNFIELD((m), \
              rte_pmd_ifd_dynfield_proto_xtr_metadata_offs, \
              uint32_t *)</pre>

<p>The mbuf dynamic field pointer for flexible descriptor's extraction metadata.</p>
<p>Definition at line <b>115</b> of file <b>rte_pmd_iavf.h</b>.</p> <h3>#define RTE_IAVF_PKT_RX_DYNF_PROTO_XTR_VLAN (rte_pmd_ifd_dynflag_proto_xtr_vlan_mask)</h3>
<p>The mbuf dynamic flag for VLAN protocol extraction metadata, it is valid when dev_args 'proto_xtr' has 'vlan' specified.</p>
<p>Definition at line <b>124</b> of file <b>rte_pmd_iavf.h</b>.</p> <h3>#define RTE_IAVF_PKT_RX_DYNF_PROTO_XTR_IPV4 (rte_pmd_ifd_dynflag_proto_xtr_ipv4_mask)</h3>
<p>The mbuf dynamic flag for IPv4 protocol extraction metadata, it is valid when dev_args 'proto_xtr' has 'ipv4' specified.</p>
<p>Definition at line <b>131</b> of file <b>rte_pmd_iavf.h</b>.</p> <h3>#define RTE_IAVF_PKT_RX_DYNF_PROTO_XTR_IPV6 (rte_pmd_ifd_dynflag_proto_xtr_ipv6_mask)</h3>
<p>The mbuf dynamic flag for IPv6 protocol extraction metadata, it is valid when dev_args 'proto_xtr' has 'ipv6' specified.</p>
<p>Definition at line <b>138</b> of file <b>rte_pmd_iavf.h</b>.</p> <h3>#define RTE_IAVF_PKT_RX_DYNF_PROTO_XTR_IPV6_FLOW (rte_pmd_ifd_dynflag_proto_xtr_ipv6_flow_mask)</h3>
<p>The mbuf dynamic flag for IPv6 with flow protocol extraction metadata, it is valid when dev_args 'proto_xtr' has 'ipv6_flow' specified.</p>
<p>Definition at line <b>145</b> of file <b>rte_pmd_iavf.h</b>.</p> <h3>#define RTE_IAVF_PKT_RX_DYNF_PROTO_XTR_TCP (rte_pmd_ifd_dynflag_proto_xtr_tcp_mask)</h3>
<p>The mbuf dynamic flag for TCP protocol extraction metadata, it is valid when dev_args 'proto_xtr' has 'tcp' specified.</p>
<p>Definition at line <b>152</b> of file <b>rte_pmd_iavf.h</b>.</p> <h3>#define RTE_IAVF_PKT_RX_DYNF_PROTO_XTR_IP_OFFSET (rte_pmd_ifd_dynflag_proto_xtr_ip_offset_mask)</h3>
<p>The mbuf dynamic flag for IP_OFFSET extraction metadata, it is valid when dev_args 'proto_xtr' has 'ip_offset' specified.</p>
<p>Definition at line <b>159</b> of file <b>rte_pmd_iavf.h</b>.</p> <h2>Function Documentation</h2> <h3>__rte_experimental int rte_pmd_iavf_reinit (uint16_t port)</h3>
<p>Request PF driver to initiate a PF-to-VF RESET and restore the device following the reset by reconfiguring and restarting the device. The port must be started before calling this function.</p>

<p><b>Parameters</b></p>
<p><i>port</i> The port identifier of the Ethernet device.</p>
<p><b>Returns</b></p>
<p>0 if successful, otherwise if a failure occurs</p> <h3>__rte_experimental <b>__rte_always_inline</b> int rte_pmd_ifd_dynf_proto_xtr_metadata_avail (void ) [static]</h3>
<p>Check if mbuf dynamic field for flexible descriptor's extraction metadata is registered.</p>

<p><b>Returns</b></p>
<p>True if registered, false otherwise.</p>
<p>Definition at line <b>171</b> of file <b>rte_pmd_iavf.h</b>.</p> <h3>__rte_experimental <b>__rte_always_inline</b> uint32_t rte_pmd_ifd_dynf_proto_xtr_metadata_get (struct <b>rte_mbuf</b> * m) [static]</h3>
<p>Get the mbuf dynamic field for flexible descriptor's extraction metadata.</p>

<p><b>Parameters</b></p>
<p><i>m</i> The pointer to the mbuf.</p>
<p><b>Returns</b></p>
<p>The saved protocol extraction metadata.</p>
<p>Definition at line <b>186</b> of file <b>rte_pmd_iavf.h</b>.</p> <h3>__rte_experimental void rte_pmd_ifd_dump_proto_xtr_metadata (struct <b>rte_mbuf</b> * m) [inline], [static]</h3>
<p>Dump the mbuf dynamic field for flexible descriptor's extraction metadata.</p>

<p><b>Parameters</b></p>
<p><i>m</i> The pointer to the mbuf.</p>
<p>Definition at line <b>199</b> of file <b>rte_pmd_iavf.h</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

---
title: "rte_pdcp_pkt_crypto_group(3)"
name: "rte_pdcp_pkt_crypto_group"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_pdcp_pkt_crypto_group/"
description: "rte_pdcp_group.h"
---

<p>rte_pdcp_group.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_common.h&gt;
#include &lt;rte_crypto.h&gt;
#include &lt;rte_cryptodev.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_pdcp_group</p><h3>Functions</h3><pre><code>static struct rte_pdcp_entity * rte_pdcp_en_from_cop (const struct rte_crypto_op *cop)
static uint16_t rte_pdcp_pkt_crypto_group (struct rte_crypto_op *cop[], struct rte_mbuf *mb[], struct rte_pdcp_group grp[], uint16_t num)</code></pre><h2>Detailed Description</h2>
<p>RTE PDCP grouping support. It is not recommended to include this file directly, include &lt;<b>rte_pdcp.h</b>&gt; instead. Provides helper functions to process completed crypto-ops and group related packets by sessions they belong to.</p>
<p>Definition in file <b>rte_pdcp_group.h</b>.</p> <h2>Function Documentation</h2> <h3>struct <b>rte_pdcp_entity</b> * rte_pdcp_en_from_cop (const struct <b>rte_crypto_op</b> * cop) [inline], [static]</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Take crypto-op as an input and extract pointer to related PDCP entity.</p>
<p><b>Parameters</b></p>
<p><i>cop</i> The address of an input <i></i><b>rte_crypto_op</b><i></i><b> structure.</b></p>
<p><b>Returns</b></p>
<p>The pointer to the related <i></i><b>rte_pdcp_entity</b><i></i><b> structure.</b></p>
<p>Definition at line <b>50</b> of file <b>rte_pdcp_group.h</b>.</p> <h3>uint16_t rte_pdcp_pkt_crypto_group (struct <b>rte_crypto_op</b> * cop[], struct <b>rte_mbuf</b> * mb[], struct <b>rte_pdcp_group</b> grp[], uint16_t num) [inline], [static]</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Take as input completed crypto ops, extract related mbufs and group them by <i></i><b>rte_pdcp_entity</b><i></i><b> they belong to. Mbuf for which the crypto operation has failed would be flagged using </b><i>RTE_MBUF_F_RX_SEC_OFFLOAD_FAILED</i><b> flag in </b><b>rte_mbuf.ol_flags</b><b>. The crypto_ops would be freed after the grouping.</b></p>

<p>Note that application must ensure only crypto-ops prepared by lib_pdcp is provided back to</p>
<p><b>See also</b></p>
<p><b>rte_pdcp_pkt_crypto_group()</b>.</p>
<p><b>Parameters</b></p>
<p><i>cop</i> The address of an array of <i>num</i> pointers to the input <i></i><b>rte_crypto_op</b><i></i><b> structures.</b>
<br/>
<i>mb</i> The address of an array of <i>num</i> pointers to output <i></i><b>rte_mbuf</b><i></i><b> structures.</b>
<br/>
<i>grp</i> The address of an array of <i>num</i> to output <i></i><b>rte_pdcp_group</b><i></i><b> structures.</b>
<br/>
<i>num</i> The maximum number of crypto-ops to process.</p>
<p><b>Returns</b></p>
<p>Number of filled elements in <i>grp</i> array.</p>
<p>Definition at line <b>83</b> of file <b>rte_pdcp_group.h</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

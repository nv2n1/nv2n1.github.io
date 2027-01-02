---
title: "rte_ipsec_pkt_crypto_group(3)"
name: "rte_ipsec_pkt_crypto_group"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_ipsec_pkt_crypto_group/"
description: "rte_ipsec_group.h"
---

<p>rte_ipsec_group.h</p> <h2>SYNOPSIS</h2>
<h3>Data Structures</h3><p>struct rte_ipsec_group</p><h3>Functions</h3><pre><code>static struct rte_ipsec_session * rte_ipsec_ses_from_crypto (const struct rte_crypto_op *cop)
static uint16_t rte_ipsec_pkt_crypto_group (const struct rte_crypto_op *cop[], struct rte_mbuf *mb[], struct rte_ipsec_group grp[], uint16_t num)</code></pre><h2>Detailed Description</h2>
<p>RTE IPsec support. It is not recommended to include this file directly, include &lt;<b>rte_ipsec.h</b>&gt; instead. Contains helper functions to process completed crypto-ops and group related packets by sessions they belong to.</p>
<p>Definition in file <b>rte_ipsec_group.h</b>.</p> <h2>Function Documentation</h2> <h3>struct <b>rte_ipsec_session</b> * rte_ipsec_ses_from_crypto (const struct <b>rte_crypto_op</b> * cop) [inline], [static]</h3>
<p>Take crypto-op as an input and extract pointer to related ipsec session.</p>
<p><b>Parameters</b></p>
<p><i>cop</i> The address of an input <i></i><b>rte_crypto_op</b><i></i><b> structure.</b></p>
<p><b>Returns</b></p>
<p>The pointer to the related <i></i><b>rte_ipsec_session</b><i></i><b> structure.</b></p>
<p>Definition at line <b>45</b> of file <b>rte_ipsec_group.h</b>.</p> <h3>uint16_t rte_ipsec_pkt_crypto_group (const struct <b>rte_crypto_op</b> * cop[], struct <b>rte_mbuf</b> * mb[], struct <b>rte_ipsec_group</b> grp[], uint16_t num) [inline], [static]</h3>
<p>Take as input completed crypto ops, extract related mbufs and group them by <b>rte_ipsec_session</b> they belong to. For mbuf which crypto-op wasn't completed successfully RTE_MBUF_F_RX_SEC_OFFLOAD_FAILED will be raised in ol_flags. Note that mbufs with undetermined SA (session-less) are not freed by the function, but are placed beyond mbufs for the last valid group. It is a user responsibility to handle them further.</p>
<p><b>Parameters</b></p>
<p><i>cop</i> The address of an array of <i>num</i> pointers to the input <i></i><b>rte_crypto_op</b><i></i><b> structures.</b>
<br/>
<i>mb</i> The address of an array of <i>num</i> pointers to output <i></i><b>rte_mbuf</b><i></i><b> structures.</b>
<br/>
<i>grp</i> The address of an array of <i>num</i> to output <i></i><b>rte_ipsec_group</b><i></i><b> structures.</b>
<br/>
<i>num</i> The maximum number of crypto-ops to process.</p>
<p><b>Returns</b></p>
<p>Number of filled elements in <i>grp</i> array.</p>
<p>Definition at line <b>82</b> of file <b>rte_ipsec_group.h</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

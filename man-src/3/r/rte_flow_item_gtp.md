---
title: "rte_flow_item_gtp(3)"
name: "rte_flow_item_gtp"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_item_gtp/"
description: "rte_flow_item_gtp"
---

<p>rte_flow_item_gtp</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h2>Detailed Description</h2>
<p>RTE_FLOW_ITEM_TYPE_GTP.</p>

<p>Matches a GTPv1 header.</p>
<p>Definition at line <b>1282</b> of file <b>rte_flow.h</b>.</p> <h2>Field Documentation</h2> <h3>uint8_t v_pt_rsv_flags</h3>
<p>Version (3b), protocol type (1b), reserved (1b), Extension header flag (1b), Sequence number flag (1b), N-PDU number flag (1b).</p>
<p>Definition at line <b>1295</b> of file <b>rte_flow.h</b>.</p> <h3>uint8_t msg_type</h3>
<p>Message type.</p>
<p>Definition at line <b>1296</b> of file <b>rte_flow.h</b>.</p> <h3><b>rte_be16_t</b> msg_len</h3>
<p>Message length.</p>
<p>Definition at line <b>1297</b> of file <b>rte_flow.h</b>.</p> <h3><b>rte_be32_t</b> teid</h3>
<p>Tunnel endpoint identifier.</p>
<p>Definition at line <b>1298</b> of file <b>rte_flow.h</b>.</p> <h3>struct <b>rte_gtp_hdr</b> hdr</h3>
<p>GTP header definition.</p>
<p>Definition at line <b>1300</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

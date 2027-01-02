---
title: "rte_table_action_encap_mpls_params(3)"
name: "rte_table_action_encap_mpls_params"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_table_action_encap_mpls_params/"
description: "rte_table_action_encap_mpls_params"
---

<p>rte_table_action_encap_mpls_params</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_table_action.h&gt;</code></pre><h3>Data Fields</h3><p>struct rte_table_action_ether_hdr ether struct rte_table_action_mpls_hdr mpls [RTE_TABLE_ACTION_MPLS_LABELS_MAX] uint32_t mpls_count int unicast</p><h2>Detailed Description</h2>
<p>MPLS encap parameters.</p>
<p>Definition at line <b>465</b> of file <b>rte_table_action.h</b>.</p> <h2>Field Documentation</h2> <h3>struct <b>rte_table_action_ether_hdr</b> ether</h3>
<p>Ethernet header.</p>
<p>Definition at line <b>467</b> of file <b>rte_table_action.h</b>.</p> <h3>struct <b>rte_table_action_mpls_hdr</b> mpls[<b>RTE_TABLE_ACTION_MPLS_LABELS_MAX</b>]</h3>
<p>MPLS header.</p>
<p>Definition at line <b>470</b> of file <b>rte_table_action.h</b>.</p> <h3>uint32_t mpls_count</h3>
<p>Number of MPLS labels in MPLS header.</p>
<p>Definition at line <b>473</b> of file <b>rte_table_action.h</b>.</p> <h3>int unicast</h3>
<p>Non-zero for MPLS unicast, zero for MPLS multicast.</p>
<p>Definition at line <b>476</b> of file <b>rte_table_action.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

---
title: "rte_table_encap_ether_qinq_pppoe(3)"
name: "rte_table_encap_ether_qinq_pppoe"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_table_encap_ether_qinq_pppoe/"
description: "rte_table_encap_ether_qinq_pppoe"
---

<p>rte_table_encap_ether_qinq_pppoe</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_table_action.h&gt;</code></pre><h3>Data Fields</h3><p>struct rte_table_action_ether_hdr ether struct rte_table_action_vlan_hdr svlan struct rte_table_action_vlan_hdr cvlan struct rte_table_action_pppoe_hdr pppoe</p><h2>Detailed Description</h2>
<p>QinQ_PPPoE encap parameters.</p>
<p>Definition at line <b>534</b> of file <b>rte_table_action.h</b>.</p> <h2>Field Documentation</h2> <h3>struct <b>rte_table_action_ether_hdr</b> ether</h3>
<p>Only valid when <i>type</i> is set to QinQ.</p>
<p>Definition at line <b>537</b> of file <b>rte_table_action.h</b>.</p> <h3>struct <b>rte_table_action_vlan_hdr</b> svlan</h3>
<p>Service VLAN header.</p>
<p>Definition at line <b>538</b> of file <b>rte_table_action.h</b>.</p> <h3>struct <b>rte_table_action_vlan_hdr</b> cvlan</h3>
<p>Customer VLAN header.</p>
<p>Definition at line <b>539</b> of file <b>rte_table_action.h</b>.</p> <h3>struct <b>rte_table_action_pppoe_hdr</b> pppoe</h3>
<p>PPPoE/PPP headers.</p>
<p>Definition at line <b>540</b> of file <b>rte_table_action.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

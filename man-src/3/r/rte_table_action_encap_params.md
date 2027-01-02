---
title: "rte_table_action_encap_params(3)"
name: "rte_table_action_encap_params"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_table_action_encap_params/"
description: "rte_table_action_encap_params"
---

<p>rte_table_action_encap_params</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_table_action.h&gt;</code></pre><h3>Data Fields</h3><p>enum rte_table_action_encap_type type</p><h2>Detailed Description</h2>
<p>Encap action parameters (per table rule).</p>
<p>Definition at line <b>544</b> of file <b>rte_table_action.h</b>.</p> <h2>Field Documentation</h2> <h3>enum <b>rte_table_action_encap_type</b> type</h3>
<p>Encapsulation type.</p>
<p>Definition at line <b>546</b> of file <b>rte_table_action.h</b>.</p> <h3>struct <b>rte_table_action_encap_ether_params</b> ether</h3>
<p>Only valid when <i>type</i> is set to Ether.</p>
<p>Definition at line <b>550</b> of file <b>rte_table_action.h</b>.</p> <h3>struct <b>rte_table_action_encap_vlan_params</b> vlan</h3>
<p>Only valid when <i>type</i> is set to VLAN.</p>
<p>Definition at line <b>553</b> of file <b>rte_table_action.h</b>.</p> <h3>struct <b>rte_table_action_encap_qinq_params</b> qinq</h3>
<p>Only valid when <i>type</i> is set to QinQ.</p>
<p>Definition at line <b>556</b> of file <b>rte_table_action.h</b>.</p> <h3>struct <b>rte_table_action_encap_mpls_params</b> mpls</h3>
<p>Only valid when <i>type</i> is set to MPLS.</p>
<p>Definition at line <b>559</b> of file <b>rte_table_action.h</b>.</p> <h3>struct <b>rte_table_action_encap_pppoe_params</b> pppoe</h3>
<p>Only valid when <i>type</i> is set to PPPoE.</p>
<p>Definition at line <b>562</b> of file <b>rte_table_action.h</b>.</p> <h3>struct <b>rte_table_action_encap_vxlan_params</b> vxlan</h3>
<p>Only valid when <i>type</i> is set to VXLAN.</p>
<p>Definition at line <b>565</b> of file <b>rte_table_action.h</b>.</p> <h3>struct <b>rte_table_encap_ether_qinq_pppoe</b> qinq_pppoe</h3>
<p>Only valid when <i>type</i> is set to QinQ_PPPoE.</p>
<p>Definition at line <b>568</b> of file <b>rte_table_action.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

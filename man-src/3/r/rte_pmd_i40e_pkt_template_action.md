---
title: "rte_pmd_i40e_pkt_template_action(3)"
name: "rte_pmd_i40e_pkt_template_action"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_pmd_i40e_pkt_template_action/"
description: "rte_pmd_i40e_pkt_template_action"
---

<p>rte_pmd_i40e_pkt_template_action</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_pmd_i40e.h&gt;</code></pre><h3>Data Fields</h3><p>uint16_t rx_queue enum rte_pmd_i40e_pkt_template_behavior behavior enum rte_pmd_i40e_pkt_template_status report_status uint8_t flex_off</p><h2>Detailed Description</h2>
<p>A structure used to define an action when raw packet template is matched.</p>
<p>Definition at line <b>258</b> of file <b>rte_pmd_i40e.h</b>.</p> <h2>Field Documentation</h2> <h3>uint16_t rx_queue</h3>
<p>queue assigned to if raw packet template match</p>
<p>Definition at line <b>260</b> of file <b>rte_pmd_i40e.h</b>.</p> <h3>enum <b>rte_pmd_i40e_pkt_template_behavior</b> behavior</h3>
<p>behavior will be taken</p>
<p>Definition at line <b>262</b> of file <b>rte_pmd_i40e.h</b>.</p> <h3>enum <b>rte_pmd_i40e_pkt_template_status</b> report_status</h3>
<p>status report option</p>
<p>Definition at line <b>264</b> of file <b>rte_pmd_i40e.h</b>.</p> <h3>uint8_t flex_off</h3>
<p>If report_status is RTE_PMD_I40E_PKT_TEMPLATE_REPORT_ID_FLEX_4 or RTE_PMD_I40E_PKT_TEMPLATE_REPORT_FLEX_8, flex_off specifies where the reported flex bytes start from in flexible payload.</p>
<p>Definition at line <b>270</b> of file <b>rte_pmd_i40e.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

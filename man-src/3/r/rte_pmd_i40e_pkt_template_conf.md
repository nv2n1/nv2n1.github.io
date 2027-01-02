---
title: "rte_pmd_i40e_pkt_template_conf(3)"
name: "rte_pmd_i40e_pkt_template_conf"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_pmd_i40e_pkt_template_conf/"
description: "rte_pmd_i40e_pkt_template_conf"
---

<p>rte_pmd_i40e_pkt_template_conf</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_pmd_i40e.h&gt;</code></pre><h3>Data Fields</h3><p>struct rte_pmd_i40e_pkt_template_input input struct rte_pmd_i40e_pkt_template_action action uint32_t soft_id</p><h2>Detailed Description</h2>
<p>A structure used to define the configuration parameters for raw packet template.</p>
<p>Definition at line <b>289</b> of file <b>rte_pmd_i40e.h</b>.</p> <h2>Field Documentation</h2> <h3>struct <b>rte_pmd_i40e_pkt_template_input</b> input</h3>
<p>the input for raw packet template.</p>
<p>Definition at line <b>291</b> of file <b>rte_pmd_i40e.h</b>.</p> <h3>struct <b>rte_pmd_i40e_pkt_template_action</b> action</h3>
<p>the action to be taken when raw packet template is matched</p>
<p>Definition at line <b>293</b> of file <b>rte_pmd_i40e.h</b>.</p> <h3>uint32_t soft_id</h3>
<p>ID, an unique software index for the raw packet template filter</p>
<p>Definition at line <b>295</b> of file <b>rte_pmd_i40e.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

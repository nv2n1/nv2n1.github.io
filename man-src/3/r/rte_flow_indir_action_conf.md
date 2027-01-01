---
title: "rte_flow_indir_action_conf(3)"
name: "rte_flow_indir_action_conf"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_indir_action_conf/"
description: "rte_flow_indir_action_conf"
---

<p>rte_flow_indir_action_conf</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t ingress:1 uint32_t egress:1 uint32_t transfer:1</p><h2>Detailed Description</h2>
<p>Specify indirect action object configuration</p>
<p>Definition at line <b>5045</b> of file <b>rte_flow.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t ingress</h3>
<p>Flow direction for the indirect action configuration.</p>

<p>Action should be valid at least for one flow direction, otherwise it is invalid for both ingress and egress rules. Action valid for rules applied to ingress traffic.</p>
<p>Definition at line <b>5053</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t egress</h3>
<p>Action valid for rules applied to egress traffic.</p>
<p>Definition at line <b>5055</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t transfer</h3>
<p>When set to 1, indicates that the action is valid for transfer traffic; otherwise, for non-transfer traffic.</p>
<p>Definition at line <b>5060</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

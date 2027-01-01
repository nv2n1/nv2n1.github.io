---
title: "rte_flow_actions_template_attr(3)"
name: "rte_flow_actions_template_attr"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_actions_template_attr/"
description: "rte_flow_actions_template_attr"
---

<p>rte_flow_actions_template_attr</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t ingress:1 uint32_t egress:1 uint32_t transfer:1</p><h2>Detailed Description</h2>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Flow actions template attributes.</p>
<p>Definition at line <b>5785</b> of file <b>rte_flow.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t ingress</h3>
<p>Flow direction for the actions template. At least one direction must be specified. Action valid for rules applied to ingress traffic.</p>
<p>Definition at line <b>5791</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t egress</h3>
<p>Action valid for rules applied to egress traffic.</p>
<p>Definition at line <b>5793</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t transfer</h3>
<p>Action valid for rules applied to transfer traffic.</p>
<p>Definition at line <b>5795</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

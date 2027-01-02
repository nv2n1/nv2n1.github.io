---
title: "rte_mtr_meter_policy_params(3)"
name: "rte_mtr_meter_policy_params"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_mtr_meter_policy_params/"
description: "rte_mtr_meter_policy_params"
---

<p>rte_mtr_meter_policy_params</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_mtr.h&gt;</code></pre><h3>Data Fields</h3><p>const struct rte_flow_action * actions [RTE_COLORS]</p><h2>Detailed Description</h2>
<p>Meter policy</p>
<p>Definition at line <b>205</b> of file <b>rte_mtr.h</b>.</p> <h2>Field Documentation</h2> <h3>const struct <b>rte_flow_action</b>* actions[<b>RTE_COLORS</b>]</h3>
<p>Policy action list per color. actions[i] potentially represents a chain of rte_flow actions terminated by the END action, exactly as specified by the rte_flow API for the flow definition, and not just a single action.</p>
<p>Definition at line <b>212</b> of file <b>rte_mtr.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

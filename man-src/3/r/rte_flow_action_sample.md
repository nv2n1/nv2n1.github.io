---
title: "rte_flow_action_sample(3)"
name: "rte_flow_action_sample"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_action_sample/"
description: "rte_flow_action_sample"
---

<p>rte_flow_action_sample</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t ratio const struct rte_flow_action * actions</p><h2>Detailed Description</h2>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this structure may change without prior notice</p>
<p>RTE_FLOW_ACTION_TYPE_SAMPLE</p>

<p>Adds a sample action to a matched flow.</p>

<p>The matching packets will be duplicated with specified ratio and applied with own set of actions with a fate action, the sampled packet could be redirected to queue or port. All the packets continue processing on the default flow path.</p>

<p>When the sample ratio is set to 1 then the packets will be 100% mirrored. Additional action list be supported to add for sampled or mirrored packets.</p>
<p>Definition at line <b>4334</b> of file <b>rte_flow.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t ratio</h3>
<p>packets sampled equals to '1/ratio'.</p>
<p>Definition at line <b>4335</b> of file <b>rte_flow.h</b>.</p> <h3>const struct <b>rte_flow_action</b>* actions</h3>
<p>sub-action list specific for the sampling hit cases.</p>
<p>Definition at line <b>4337</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

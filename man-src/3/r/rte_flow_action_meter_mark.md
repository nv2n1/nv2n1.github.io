---
title: "rte_flow_action_meter_mark(3)"
name: "rte_flow_action_meter_mark"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_action_meter_mark/"
description: "rte_flow_action_meter_mark"
---

<p>rte_flow_action_meter_mark</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h3>Data Fields</h3><p>struct rte_flow_meter_profile * profile int color_mode int state</p><h2>Detailed Description</h2>
<p>RTE_FLOW_ACTION_TYPE_METER_MARK</p>

<p>Traffic metering and marking (MTR).</p>

<p>Meters a packet stream and marks its packets either green, yellow, or red according to the specified profile. The policy is optional and may be specified for defining subsequent actions based on a color assigned by MTR. Alternatively, the METER_COLOR item may be used for this.</p>
<p>Definition at line <b>4157</b> of file <b>rte_flow.h</b>.</p> <h2>Field Documentation</h2> <h3>struct rte_flow_meter_profile* profile</h3>
<p>&lt; Profile config retrieved with rte_mtr_profile_get(). Policy config retrieved with rte_mtr_policy_get().</p>
<p>Definition at line <b>4160</b> of file <b>rte_flow.h</b>.</p> <h3>int color_mode</h3>
<p>Metering mode: 0 - Color-Blind, 1 - Color-Aware.</p>
<p>Definition at line <b>4164</b> of file <b>rte_flow.h</b>.</p> <h3>int state</h3>
<p>Metering state: 0 - Disabled, 1 - Enabled.</p>
<p>Definition at line <b>4166</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

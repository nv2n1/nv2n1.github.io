---
title: "rte_flow_action_vf(3)"
name: "rte_flow_action_vf"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_action_vf/"
description: "rte_flow_action_vf"
---

<p>rte_flow_action_vf</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t original:1 uint32_t reserved:31 uint32_t id</p><h2>Detailed Description</h2>
<p><b>Deprecated</b></p>  <p><b>See also</b></p>
<p><b>RTE_FLOW_ACTION_TYPE_PORT_REPRESENTOR</b></p>
<p><b>RTE_FLOW_ACTION_TYPE_REPRESENTED_PORT</b></p> <p>RTE_FLOW_ACTION_TYPE_VF</p>

<p>Directs matching traffic to a given virtual function of the current device.</p>

<p>Packets matched by a VF pattern item can be redirected to their original VF ID instead of the specified one. This parameter may not be available and is not guaranteed to work properly if the VF part is matched by a prior flow rule or if packets are not addressed to a VF in the first place.</p>
<p>Definition at line <b>3535</b> of file <b>rte_flow.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t original</h3>
<p>Use original VF ID if possible.</p>
<p>Definition at line <b>3536</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t reserved</h3>
<p>Reserved, must be zero.</p>
<p>Definition at line <b>3537</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t id</h3>
<p>VF ID.</p>
<p>Definition at line <b>3538</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

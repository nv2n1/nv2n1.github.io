---
title: "rte_flow_action_nvgre_encap(3)"
name: "rte_flow_action_nvgre_encap"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_action_nvgre_encap/"
description: "rte_flow_action_nvgre_encap"
---

<p>rte_flow_action_nvgre_encap</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h3>Data Fields</h3><p>struct rte_flow_item * definition</p><h2>Detailed Description</h2>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this structure may change without prior notice</p>
<p>RTE_FLOW_ACTION_TYPE_NVGRE_ENCAP</p>

<p>NVGRE tunnel end-point encapsulation data definition</p>

<p>The tunnel definition is provided through the flow item pattern the provided pattern must conform with RFC7637. The flow definition must be provided in order from the RTE_FLOW_ITEM_TYPE_ETH definition up the end item which is specified by RTE_FLOW_ITEM_TYPE_END.</p>

<p>The mask field allows user to specify which fields in the flow item definitions can be ignored and which have valid data and can be used verbatim.</p>

<p>Note: the last field is not used in the definition of a tunnel and can be ignored.</p>

<p>Valid flow definition for RTE_FLOW_ACTION_TYPE_NVGRE_ENCAP include:</p>

<ul> <li>ETH / IPV4 / NVGRE / END</li> <li>ETH / VLAN / IPV6 / NVGRE / END</li>
</ul>
<p>Definition at line <b>3733</b> of file <b>rte_flow.h</b>.</p> <h2>Field Documentation</h2> <h3>struct <b>rte_flow_item</b>* definition</h3>
<p>Encapsulating nvgre tunnel definition (terminated by the END pattern item).</p>
<p>Definition at line <b>3738</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

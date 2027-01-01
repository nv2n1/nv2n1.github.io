---
title: "rte_flow_action_mark(3)"
name: "rte_flow_action_mark"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_action_mark/"
description: "rte_flow_action_mark"
---

<p>rte_flow_action_mark</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t id</p><h2>Detailed Description</h2>
<p>RTE_FLOW_ACTION_TYPE_MARK</p>

<p>Attaches an integer value to packets and sets RTE_MBUF_F_RX_FDIR and RTE_MBUF_F_RX_FDIR_ID mbuf flags.</p>

<p>This value is arbitrary and application-defined. Maximum allowed value depends on the underlying implementation. It is returned in the hash.fdir.hi mbuf field.</p>
<p>Definition at line <b>3343</b> of file <b>rte_flow.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t id</h3>
<p>Integer value to return with packets.</p>
<p>Definition at line <b>3344</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

---
title: "rte_flow_restore_info(3)"
name: "rte_flow_restore_info"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_restore_info/"
description: "rte_flow_restore_info"
---

<p>rte_flow_restore_info</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h3>Data Fields</h3><p>uint64_t flags uint32_t group_id struct rte_flow_tunnel tunnel</p><h2>Detailed Description</h2>
<p>Restore information structure to communicate the current packet processing state when some of the processing pipeline is done in hardware and should continue in software.</p>
<p>Definition at line <b>5250</b> of file <b>rte_flow.h</b>.</p> <h2>Field Documentation</h2> <h3>uint64_t flags</h3>
<p>Bitwise flags (RTE_FLOW_RESTORE_INFO_*) to indicate validation of other fields in struct <b>rte_flow_restore_info</b>.</p>
<p>Definition at line <b>5255</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t group_id</h3>
<p>Group ID where packed missed</p>
<p>Definition at line <b>5256</b> of file <b>rte_flow.h</b>.</p> <h3>struct rte_flow_tunnel tunnel</h3>
<p>Tunnel information.</p>
<p>Definition at line <b>5257</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

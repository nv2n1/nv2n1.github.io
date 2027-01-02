---
title: "rte_pmd_dlb2_port_param(3)"
name: "rte_pmd_dlb2_port_param"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_pmd_dlb2_port_param/"
description: "rte_pmd_dlb2_port_param"
---

<p>rte_pmd_dlb2_port_param</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_pmd_dlb2.h&gt;</code></pre><h3>Data Fields</h3><p>uint16_t inflight_threshold: 12 uint16_t port_hl</p><h2>Detailed Description</h2>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this structure may change without prior notice</p>
<p>Sets TDT threshold and HL size for a DLB2 port.</p>
<p>Definition at line <b>107</b> of file <b>rte_pmd_dlb2.h</b>.</p> <h2>Field Documentation</h2> <h3>uint16_t inflight_threshold</h3>
<p>Inflight threshold for re-enabling the event port after TDT trigger disables it</p>
<p>Definition at line <b>108</b> of file <b>rte_pmd_dlb2.h</b>.</p> <h3>uint16_t port_hl</h3>
<p>Number of History List entries allocated to a DLB Loadbalance port.</p>
<p>Definition at line <b>112</b> of file <b>rte_pmd_dlb2.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

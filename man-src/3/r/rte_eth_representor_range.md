---
title: "rte_eth_representor_range(3)"
name: "rte_eth_representor_range"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_eth_representor_range/"
description: "rte_eth_representor_range"
---

<p>rte_eth_representor_range</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_ethdev.h&gt;</code></pre><h3>Data Fields</h3><p>enum rte_eth_representor_type type int controller int pf uint32_t id_base uint32_t id_end char name [RTE_DEV_NAME_MAX_LEN]</p><h2>Detailed Description</h2>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this structure may change without prior notice.</p>
<p>Ethernet device representor ID range entry</p>
<p>Definition at line <b>5753</b> of file <b>rte_ethdev.h</b>.</p> <h2>Field Documentation</h2> <h3>enum <b>rte_eth_representor_type</b> type</h3>
<p>Representor type</p>
<p>Definition at line <b>5754</b> of file <b>rte_ethdev.h</b>.</p> <h3>int controller</h3>
<p>Controller index</p>
<p>Definition at line <b>5755</b> of file <b>rte_ethdev.h</b>.</p> <h3>int pf</h3>
<p>Physical function index</p>
<p>Definition at line <b>5756</b> of file <b>rte_ethdev.h</b>.</p> <h3>int vf</h3>
<p>VF start index</p>
<p>Definition at line <b>5759</b> of file <b>rte_ethdev.h</b>.</p> <h3>int sf</h3>
<p>SF start index</p>
<p>Definition at line <b>5760</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint32_t id_base</h3>
<p>Representor ID start index</p>
<p>Definition at line <b>5762</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint32_t id_end</h3>
<p>Representor ID end index</p>
<p>Definition at line <b>5763</b> of file <b>rte_ethdev.h</b>.</p> <h3>char name[RTE_DEV_NAME_MAX_LEN]</h3>
<p>Representor name</p>
<p>Definition at line <b>5764</b> of file <b>rte_ethdev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

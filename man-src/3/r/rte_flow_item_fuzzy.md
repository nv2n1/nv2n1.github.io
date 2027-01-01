---
title: "rte_flow_item_fuzzy(3)"
name: "rte_flow_item_fuzzy"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_item_fuzzy/"
description: "rte_flow_item_fuzzy"
---

<p>rte_flow_item_fuzzy</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t thresh</p><h2>Detailed Description</h2>
<p>RTE_FLOW_ITEM_TYPE_FUZZY</p>

<p>Fuzzy pattern match, expect faster than default.</p>

<p>This is for device that support fuzzy match option. Usually a fuzzy match is fast but the cost is accuracy. i.e. Signature Match only match pattern's hash value, but it is possible two different patterns have the same hash value.</p>

<p>Matching accuracy level can be configure by threshold. Driver can divide the range of threshold and map to different accuracy levels that device support.</p>

<p>Threshold 0 means perfect match (no fuzziness), while threshold 0xffffffff means fuzziest match.</p>
<p>Definition at line <b>1266</b> of file <b>rte_flow.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t thresh</h3>
<p>Accuracy threshold.</p>
<p>Definition at line <b>1267</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

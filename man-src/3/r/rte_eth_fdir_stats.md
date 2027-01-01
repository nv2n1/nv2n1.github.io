---
title: "rte_eth_fdir_stats(3)"
name: "rte_eth_fdir_stats"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_eth_fdir_stats/"
description: "rte_eth_fdir_stats"
---

<p>rte_eth_fdir_stats</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_eth_ctrl.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t collision uint32_t free uint32_t maxhash uint32_t maxlen uint64_t add uint64_t remove uint64_t f_add uint64_t f_remove uint32_t guarant_cnt uint32_t best_cnt</p><h2>Detailed Description</h2>
<p>A structure used to define the statistics of flow director. It supports RTE_ETH_FILTER_FDIR with RTE_ETH_FILTER_STATS operation.</p>
<p>Definition at line <b>471</b> of file <b>rte_eth_ctrl.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t collision</h3>
<p>Number of filters with collision.</p>
<p>Definition at line <b>472</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>uint32_t free</h3>
<p>Number of free filters.</p>
<p>Definition at line <b>473</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>uint32_t maxhash</h3>
<p>The lookup hash value of the added filter that updated the value of the MAXLEN field</p>
<p>Definition at line <b>474</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>uint32_t maxlen</h3>
<p>Longest linked list of filters.</p>
<p>Definition at line <b>477</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>uint64_t add</h3>
<p>Number of added filters.</p>
<p>Definition at line <b>478</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>uint64_t remove</h3>
<p>Number of removed filters.</p>
<p>Definition at line <b>479</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>uint64_t f_add</h3>
<p>Number of failed added filters.</p>
<p>Definition at line <b>480</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>uint64_t f_remove</h3>
<p>Number of failed removed filters.</p>
<p>Definition at line <b>481</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>uint32_t guarant_cnt</h3>
<p>Number of filters in guaranteed spaces.</p>
<p>Definition at line <b>482</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>uint32_t best_cnt</h3>
<p>Number of filters in best effort spaces.</p>
<p>Definition at line <b>483</b> of file <b>rte_eth_ctrl.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

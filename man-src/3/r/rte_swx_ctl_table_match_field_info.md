---
title: "rte_swx_ctl_table_match_field_info(3)"
name: "rte_swx_ctl_table_match_field_info"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_swx_ctl_table_match_field_info/"
description: "rte_swx_ctl_table_match_field_info"
---

<p>rte_swx_ctl_table_match_field_info</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_swx_ctl.h&gt;</code></pre><h3>Data Fields</h3><p>enum rte_swx_table_match_type match_type int is_header uint32_t n_bits uint32_t offset</p><h2>Detailed Description</h2>
<p>Table match field info.</p>

<p>If (n_bits, offset) are known for all the match fields of the table, then the table (key_offset, key_size, key_mask0) can be computed.</p>
<p>Definition at line <b>273</b> of file <b>rte_swx_ctl.h</b>.</p> <h2>Field Documentation</h2> <h3>enum <b>rte_swx_table_match_type</b> match_type</h3>
<p>Match type of the current match field.</p>
<p>Definition at line <b>275</b> of file <b>rte_swx_ctl.h</b>.</p> <h3>int is_header</h3>
<p>Non-zero (true) when the current match field is part of a registered header, zero (false) when it is part of the registered meta-data.</p>
<p>Definition at line <b>280</b> of file <b>rte_swx_ctl.h</b>.</p> <h3>uint32_t n_bits</h3>
<p>Match field size (in bits).</p>
<p>Definition at line <b>283</b> of file <b>rte_swx_ctl.h</b>.</p> <h3>uint32_t offset</h3>
<p>Match field offset within its parent struct (one of the headers or the meta-data).</p>
<p>Definition at line <b>288</b> of file <b>rte_swx_ctl.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

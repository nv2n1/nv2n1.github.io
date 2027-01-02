---
title: "rte_swx_table_selector_params(3)"
name: "rte_swx_table_selector_params"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_swx_table_selector_params/"
description: "rte_swx_table_selector_params"
---

<p>rte_swx_table_selector_params</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_swx_table_selector.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t group_id_offset uint32_t selector_size uint32_t selector_offset uint8_t * selector_mask uint32_t member_id_offset uint32_t n_groups_max uint32_t n_members_per_group_max</p><h2>Detailed Description</h2>
<p>Selector table creation parameters.</p>
<p>Definition at line <b>25</b> of file <b>rte_swx_table_selector.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t group_id_offset</h3>
<p>Group ID offset.</p>
<p>Definition at line <b>27</b> of file <b>rte_swx_table_selector.h</b>.</p> <h3>uint32_t selector_size</h3>
<p>Selector size in bytes. Must be non-zero.</p>
<p>Definition at line <b>30</b> of file <b>rte_swx_table_selector.h</b>.</p> <h3>uint32_t selector_offset</h3>
<p>Offset of the first byte of the selector within the selector buffer.</p>
<p>Definition at line <b>33</b> of file <b>rte_swx_table_selector.h</b>.</p> <h3>uint8_t* selector_mask</h3>
<p>Mask of <i>selector_size</i> bytes logically laid over the bytes at positions selector_offset* .. (<i>selector_offset</i> + <i>selector_size</i> - 1) of the selector buffer in order to specify which bits from the selector buffer are part of the selector and which ones are not. A bit value of 1 in the <i>selector_mask</i> means the respective bit in the selector buffer is part of the selector, while a bit value of 0 means the opposite. A NULL value means that all the bits are part of the selector, i.e. the <i>selector_mask</i> is an all-ones mask.</p>
<p>Definition at line <b>43</b> of file <b>rte_swx_table_selector.h</b>.</p> <h3>uint32_t member_id_offset</h3>
<p>Member ID offset.</p>
<p>Definition at line <b>46</b> of file <b>rte_swx_table_selector.h</b>.</p> <h3>uint32_t n_groups_max</h3>
<p>Maximum number of groups. Must be non-zero.</p>
<p>Definition at line <b>49</b> of file <b>rte_swx_table_selector.h</b>.</p> <h3>uint32_t n_members_per_group_max</h3>
<p>Maximum number of members per group. Must be non-zero.</p>
<p>Definition at line <b>52</b> of file <b>rte_swx_table_selector.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

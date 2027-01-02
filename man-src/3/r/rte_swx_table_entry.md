---
title: "rte_swx_table_entry(3)"
name: "rte_swx_table_entry"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_swx_table_entry/"
description: "rte_swx_table_entry"
---

<p>rte_swx_table_entry</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_swx_table.h&gt;</code></pre><h3>Public Member Functions</h3><p>RTE_TAILQ_ENTRY (rte_swx_table_entry) node</p><h3>Data Fields</h3><p>uint8_t * key uint8_t * key_mask uint64_t key_signature uint32_t key_priority uint64_t action_id uint8_t * action_data</p><h2>Detailed Description</h2>
<p>Table entry.</p>
<p>Definition at line <b>72</b> of file <b>rte_swx_table.h</b>.</p> <h2>Member Function Documentation</h2> <h3>RTE_TAILQ_ENTRY (<b>rte_swx_table_entry</b> )</h3>
<p>Used to facilitate the membership of this table entry to a linked list.</p> <h2>Field Documentation</h2> <h3>uint8_t* key</h3>
<p>Key value for the current entry. Array of <i>key_size</i> bytes or NULL if the <i>key_size</i> for the current table is 0.</p>
<p>Definition at line <b>81</b> of file <b>rte_swx_table.h</b>.</p> <h3>uint8_t* key_mask</h3>
<p>Key mask for the current entry. Array of <i>key_size</i> bytes that is logically and'ed with <i>key_mask0</i> of the current table. A NULL value means that all the key bits already enabled by <i>key_mask0</i> are part of the key of the current entry.</p>
<p>Definition at line <b>88</b> of file <b>rte_swx_table.h</b>.</p> <h3>uint64_t key_signature</h3>
<p>Placeholder for a possible compressed version of the <i>key</i> and <i>key_mask</i> of the current entry. Typically a hash signature, its main purpose is to the linked list search operation. Should be ignored by the API functions below.</p>
<p>Definition at line <b>95</b> of file <b>rte_swx_table.h</b>.</p> <h3>uint32_t key_priority</h3>
<p>Key priority for the current entry. Useful for wildcard match (as match rules are commonly overlapping with other rules), ignored for exact match (as match rules never overlap, hence all rules have the same match priority) and for LPM (match priority is driven by the prefix length, with non-overlapping prefixes essentially having the same match priority). Value 0 indicates the highest match priority.</p>
<p>Definition at line <b>104</b> of file <b>rte_swx_table.h</b>.</p> <h3>uint64_t action_id</h3>
<p>Action ID for the current entry.</p>
<p>Definition at line <b>107</b> of file <b>rte_swx_table.h</b>.</p> <h3>uint8_t* action_data</h3>
<p>Action data for the current entry. Considering S as the action data size of the <i>action_id</i> action, which must be less than or equal to the table <i>action_data_size</i>, the <i>action_data</i> field must point to an array of S bytes when S is non-zero. The <i>action_data</i> field is ignored when S is zero.</p>
<p>Definition at line <b>115</b> of file <b>rte_swx_table.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

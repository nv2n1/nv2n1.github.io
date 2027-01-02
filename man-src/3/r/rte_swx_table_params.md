---
title: "rte_swx_table_params(3)"
name: "rte_swx_table_params"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_swx_table_params/"
description: "rte_swx_table_params"
---

<p>rte_swx_table_params</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_swx_table.h&gt;</code></pre><h3>Data Fields</h3><p>enum rte_swx_table_match_type match_type uint32_t key_size uint32_t key_offset uint8_t * key_mask0 uint32_t action_data_size rte_swx_hash_func_t hash_func uint32_t n_keys_max</p><h2>Detailed Description</h2>
<p>Table creation parameters.</p>
<p>Definition at line <b>33</b> of file <b>rte_swx_table.h</b>.</p> <h2>Field Documentation</h2> <h3>enum <b>rte_swx_table_match_type</b> match_type</h3>
<p>Table match type.</p>
<p>Definition at line <b>35</b> of file <b>rte_swx_table.h</b>.</p> <h3>uint32_t key_size</h3>
<p>Key size in bytes.</p>
<p>Definition at line <b>38</b> of file <b>rte_swx_table.h</b>.</p> <h3>uint32_t key_offset</h3>
<p>Offset of the first byte of the key within the key buffer.</p>
<p>Definition at line <b>41</b> of file <b>rte_swx_table.h</b>.</p> <h3>uint8_t* key_mask0</h3>
<p>Mask of <i>key_size</i> bytes logically laid over the bytes at positions <i>key_offset</i> .. (<i>key_offset</i> + <i>key_size</i> - 1) of the key buffer in order to specify which bits from the key buffer are part of the key and which ones are not. A bit value of 1 in the <i>key_mask0</i> means the respective bit in the key buffer is part of the key, while a bit value of 0 means the opposite. A NULL value means that all the bits are part of the key, i.e. the <i>key_mask0</i> is an all-ones mask.</p>
<p>Definition at line <b>51</b> of file <b>rte_swx_table.h</b>.</p> <h3>uint32_t action_data_size</h3>
<p>Maximum size (in bytes) of the action data. The data stored in the table for each entry is equal to <i>action_data_size</i> plus 8 bytes, which are used to store the action ID.</p>
<p>Definition at line <b>57</b> of file <b>rte_swx_table.h</b>.</p> <h3><b>rte_swx_hash_func_t</b> hash_func</h3>
<p>Hash function. Ignored when not needed by the table implementation. When needed but set to NULL, the table implementation will select the hash function to use.</p>
<p>Definition at line <b>63</b> of file <b>rte_swx_table.h</b>.</p> <h3>uint32_t n_keys_max</h3>
<p>Maximum number of keys to be stored in the table together with their associated data.</p>
<p>Definition at line <b>68</b> of file <b>rte_swx_table.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

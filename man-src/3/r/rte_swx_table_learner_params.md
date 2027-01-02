---
title: "rte_swx_table_learner_params(3)"
name: "rte_swx_table_learner_params"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_swx_table_learner_params/"
description: "rte_swx_table_learner_params"
---

<p>rte_swx_table_learner_params</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_swx_table_learner.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t key_size uint32_t key_offset uint8_t * key_mask0 uint32_t action_data_size rte_swx_hash_func_t hash_func uint32_t n_keys_max uint32_t * key_timeout uint32_t n_key_timeouts</p><h2>Detailed Description</h2>
<p>Learner table creation parameters.</p>
<p>Definition at line <b>62</b> of file <b>rte_swx_table_learner.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t key_size</h3>
<p>Key size in bytes. Must be non-zero.</p>
<p>Definition at line <b>64</b> of file <b>rte_swx_table_learner.h</b>.</p> <h3>uint32_t key_offset</h3>
<p>Offset of the first byte of the key within the key buffer.</p>
<p>Definition at line <b>67</b> of file <b>rte_swx_table_learner.h</b>.</p> <h3>uint8_t* key_mask0</h3>
<p>Mask of <i>key_size</i> bytes logically laid over the bytes at positions <i>key_offset</i> .. (<i>key_offset</i> + <i>key_size</i> - 1) of the key buffer in order to specify which bits from the key buffer are part of the key and which ones are not. A bit value of 1 in the <i>key_mask0</i> means the respective bit in the key buffer is part of the key, while a bit value of 0 means the opposite. A NULL value means that all the bits are part of the key, i.e. the <i>key_mask0</i> is an all-ones mask.</p>
<p>Definition at line <b>76</b> of file <b>rte_swx_table_learner.h</b>.</p> <h3>uint32_t action_data_size</h3>
<p>Maximum size (in bytes) of the action data. The data stored in the table for each entry is equal to <i>action_data_size</i> plus 8 bytes, which are used to store the action ID.</p>
<p>Definition at line <b>81</b> of file <b>rte_swx_table_learner.h</b>.</p> <h3><b>rte_swx_hash_func_t</b> hash_func</h3>
<p>Hash function. When NULL, the default hash function will be used.</p>
<p>Definition at line <b>85</b> of file <b>rte_swx_table_learner.h</b>.</p> <h3>uint32_t n_keys_max</h3>
<p>Maximum number of keys to be stored in the table together with their associated data.</p>
<p>Definition at line <b>88</b> of file <b>rte_swx_table_learner.h</b>.</p> <h3>uint32_t* key_timeout</h3>
<p>The set of all possible key timeout values measured in seconds. Each value must be non-zero. Each table key expires and is automatically deleted from the table after this many seconds.</p>
<p>Definition at line <b>94</b> of file <b>rte_swx_table_learner.h</b>.</p> <h3>uint32_t n_key_timeouts</h3>
<p>Number of possible key timeout values present in the <i>key_timeout</i> set. It must be less than or equal to <i>RTE_SWX_TABLE_LEARNER_N_KEY_TIMEOUTS_MAX</i>.</p>
<p>Definition at line <b>99</b> of file <b>rte_swx_table_learner.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

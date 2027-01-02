---
title: "rte_pmd_mlx5_geneve_tlv(3)"
name: "rte_pmd_mlx5_geneve_tlv"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_pmd_mlx5_geneve_tlv/"
description: "rte_pmd_mlx5_geneve_tlv"
---

<p>rte_pmd_mlx5_geneve_tlv</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_pmd_mlx5.h&gt;</code></pre><h3>Data Fields</h3><p>rte_be16_t option_class uint8_t option_type uint8_t option_len uint8_t match_on_class_mode uint8_t offset uint8_t sample_len rte_be32_t * match_data_mask</p><h2>Detailed Description</h2>
<p>User configuration structure using to create parser for single GENEVE TLV option.</p>
<p>Definition at line <b>288</b> of file <b>rte_pmd_mlx5.h</b>.</p> <h2>Field Documentation</h2> <h3><b>rte_be16_t</b> option_class</h3>
<p>The class of the GENEVE TLV option. Relevant only when 'match_on_class_mode' is 1.</p>
<p>Definition at line <b>293</b> of file <b>rte_pmd_mlx5.h</b>.</p> <h3>uint8_t option_type</h3>
<p>The type of the GENEVE TLV option. This field is the identifier of the option.</p>
<p>Definition at line <b>298</b> of file <b>rte_pmd_mlx5.h</b>.</p> <h3>uint8_t option_len</h3>
<p>The length of the GENEVE TLV option data excluding the option header in DW granularity.</p>
<p>Definition at line <b>303</b> of file <b>rte_pmd_mlx5.h</b>.</p> <h3>uint8_t match_on_class_mode</h3>
<p>Indicator about class field role in this option: 0 - class is ignored. 1 - class is fixed (the class defines the option along with the type). 2 - class matching per flow.</p>
<p>Definition at line <b>310</b> of file <b>rte_pmd_mlx5.h</b>.</p> <h3>uint8_t offset</h3>
<p>The offset of the first sample in DW granularity. This offset is relative to first of option data. The 'match_data_mask' corresponds to option data since this offset.</p>
<p>Definition at line <b>316</b> of file <b>rte_pmd_mlx5.h</b>.</p> <h3>uint8_t sample_len</h3>
<p>The number of DW to sample. This field describes the length of 'match_data_mask' in DW granularity.</p>
<p>Definition at line <b>322</b> of file <b>rte_pmd_mlx5.h</b>.</p> <h3><b>rte_be32_t</b>* match_data_mask</h3>
<p>Array of DWs which each bit marks if this bit should be sampled. Each nonzero DW consumes one DW from maximum 7 DW in total.</p>
<p>Definition at line <b>327</b> of file <b>rte_pmd_mlx5.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

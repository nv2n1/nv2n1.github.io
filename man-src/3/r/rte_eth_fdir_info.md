---
title: "rte_eth_fdir_info(3)"
name: "rte_eth_fdir_info"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_eth_fdir_info/"
description: "rte_eth_fdir_info"
---

<p>rte_eth_fdir_info</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_eth_ctrl.h&gt;</code></pre><h3>Data Fields</h3><p>enum rte_fdir_mode mode struct rte_eth_fdir_flex_conf flex_conf uint32_t guarant_spc uint32_t best_spc uint64_t flow_types_mask [RTE_FLOW_MASK_ARRAY_SIZE] uint32_t max_flexpayload uint32_t flex_payload_unit uint32_t max_flex_payload_segment_num uint16_t flex_payload_limit uint32_t flex_bitmask_unit uint32_t max_flex_bitmask_num</p><h2>Detailed Description</h2>
<p>A structure used to get the information of flow director filter. It supports RTE_ETH_FILTER_FDIR with RTE_ETH_FILTER_INFO operation. It includes the mode, flexible payload configuration information, capabilities and supported flow types, flexible payload characters. It can be gotten to help taking specific configurations per device.</p>
<p>Definition at line <b>440</b> of file <b>rte_eth_ctrl.h</b>.</p> <h2>Field Documentation</h2> <h3>enum <b>rte_fdir_mode</b> mode</h3>
<p>Flow director mode</p>
<p>Definition at line <b>441</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>struct <b>rte_eth_fdir_flex_conf</b> flex_conf</h3>
<p>Flex payload configuration information</p>
<p>Definition at line <b>444</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>uint32_t guarant_spc</h3>
<p>Guaranteed spaces.</p>
<p>Definition at line <b>445</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>uint32_t best_spc</h3>
<p>Best effort spaces.</p>
<p>Definition at line <b>446</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>uint64_t flow_types_mask[RTE_FLOW_MASK_ARRAY_SIZE]</h3>
<p>Bit mask for every supported flow type.</p>
<p>Definition at line <b>448</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>uint32_t max_flexpayload</h3>
<p>Total flex payload in bytes.</p>
<p>Definition at line <b>449</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>uint32_t flex_payload_unit</h3>
<p>Flexible payload unit in bytes. Size and alignments of all flex payload segments should be multiplies of this value.</p>
<p>Definition at line <b>452</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>uint32_t max_flex_payload_segment_num</h3>
<p>Max number of flexible payload continuous segments. Each segment should be a multiple of flex_payload_unit.</p>
<p>Definition at line <b>455</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>uint16_t flex_payload_limit</h3>
<p>Maximum src_offset in bytes allowed. It indicates that src_offset[i] in struct <b>rte_eth_flex_payload_cfg</b> should be less than this value.</p>
<p>Definition at line <b>459</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>uint32_t flex_bitmask_unit</h3>
<p>Flex bitmask unit in bytes. Size of flex bitmasks should be a multiply of this value.</p>
<p>Definition at line <b>462</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>uint32_t max_flex_bitmask_num</h3>
<p>Max supported size of flex bitmasks in flex_bitmask_unit</p>
<p>Definition at line <b>464</b> of file <b>rte_eth_ctrl.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

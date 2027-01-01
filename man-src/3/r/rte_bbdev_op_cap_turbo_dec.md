---
title: "rte_bbdev_op_cap_turbo_dec(3)"
name: "rte_bbdev_op_cap_turbo_dec"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_bbdev_op_cap_turbo_dec/"
description: "rte_bbdev_op_cap_turbo_dec"
---

<p>rte_bbdev_op_cap_turbo_dec</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_bbdev_op.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t capability_flags int8_t max_llr_modulus uint8_t num_buffers_src uint8_t num_buffers_hard_out uint8_t num_buffers_soft_out</p><h2>Detailed Description</h2>
<p>List of the capabilities for the Turbo Decoder</p>
<p>Definition at line <b>853</b> of file <b>rte_bbdev_op.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t capability_flags</h3>
<p>Flags from <b>rte_bbdev_op_td_flag_bitmasks</b></p>
<p>Definition at line <b>855</b> of file <b>rte_bbdev_op.h</b>.</p> <h3>int8_t max_llr_modulus</h3>
<p>Maximal LLR absolute value. Acceptable LLR values lie in range [-max_llr_modulus, max_llr_modulus].</p>
<p>Definition at line <b>859</b> of file <b>rte_bbdev_op.h</b>.</p> <h3>uint8_t num_buffers_src</h3>
<p>Num input code block buffers Num input code block buffers</p>
<p>Definition at line <b>861</b> of file <b>rte_bbdev_op.h</b>.</p> <h3>uint8_t num_buffers_hard_out</h3>
<p>Num hard output code block buffers</p>
<p>Definition at line <b>863</b> of file <b>rte_bbdev_op.h</b>.</p> <h3>uint8_t num_buffers_soft_out</h3>
<p>Num soft output code block buffers if supported by the driver</p>
<p>Definition at line <b>865</b> of file <b>rte_bbdev_op.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

---
title: "rte_bbdev_op_cap_ldpc_dec(3)"
name: "rte_bbdev_op_cap_ldpc_dec"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_bbdev_op_cap_ldpc_dec/"
description: "rte_bbdev_op_cap_ldpc_dec"
---

<p>rte_bbdev_op_cap_ldpc_dec</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_bbdev_op.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t capability_flags int8_t llr_size int8_t llr_decimals uint16_t num_buffers_src uint16_t num_buffers_hard_out uint16_t num_buffers_soft_out</p><h2>Detailed Description</h2>
<p>List of the capabilities for the LDPC Decoder</p>
<p>Definition at line <b>879</b> of file <b>rte_bbdev_op.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t capability_flags</h3>
<p>Flags from <b>rte_bbdev_op_ldpcdec_flag_bitmasks</b></p>
<p>Definition at line <b>881</b> of file <b>rte_bbdev_op.h</b>.</p> <h3>int8_t llr_size</h3>
<p>LLR size in bits. LLR is a two’s complement number.</p>
<p>Definition at line <b>883</b> of file <b>rte_bbdev_op.h</b>.</p> <h3>int8_t llr_decimals</h3>
<p>LLR numbers of decimals bit for arithmetic representation</p>
<p>Definition at line <b>885</b> of file <b>rte_bbdev_op.h</b>.</p> <h3>uint16_t num_buffers_src</h3>
<p>Num input code block buffers</p>
<p>Definition at line <b>887</b> of file <b>rte_bbdev_op.h</b>.</p> <h3>uint16_t num_buffers_hard_out</h3>
<p>Num hard output code block buffers</p>
<p>Definition at line <b>889</b> of file <b>rte_bbdev_op.h</b>.</p> <h3>uint16_t num_buffers_soft_out</h3>
<p>Num soft output code block buffers if supported by the driver</p>
<p>Definition at line <b>891</b> of file <b>rte_bbdev_op.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

---
title: "rte_ml_op(3)"
name: "rte_ml_op"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_ml_op/"
description: "rte_ml_op"
---

<p>rte_ml_op</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_mldev.h&gt;</code></pre><h3>Data Fields</h3><p>uint16_t model_id uint16_t nb_batches uint32_t reserved struct rte_mempool * mempool struct rte_ml_buff_seg ** input struct rte_ml_buff_seg ** output enum rte_ml_op_status status uint64_t impl_opaque</p><h2>Detailed Description</h2>
<p>ML Operation.</p>

<p>This structure contains data related to performing an ML operation on the buffers using the model specified through model_id.</p>
<p>Definition at line <b>437</b> of file <b>rte_mldev.h</b>.</p> <h2>Field Documentation</h2> <h3>uint16_t model_id</h3>
<p>Model ID to be used for the operation.</p>
<p>Definition at line <b>438</b> of file <b>rte_mldev.h</b>.</p> <h3>uint16_t nb_batches</h3>
<p>Number of batches. Minimum value must be one. Input buffer must hold inference data for each batch as contiguous.</p>
<p>Definition at line <b>440</b> of file <b>rte_mldev.h</b>.</p> <h3>uint32_t reserved</h3>
<p>Reserved for future use.</p>
<p>Definition at line <b>444</b> of file <b>rte_mldev.h</b>.</p> <h3>struct <b>rte_mempool</b>* mempool</h3>
<p>Pool from which operation is allocated.</p>
<p>Definition at line <b>446</b> of file <b>rte_mldev.h</b>.</p> <h3>struct <b>rte_ml_buff_seg</b>** input</h3>
<p>Array of buffer segments to hold the inference input data.</p>

<p>When the model supports IO layout RTE_ML_IO_LAYOUT_PACKED, size of the array is 1.</p>

<p>When the model supports IO layout RTE_ML_IO_LAYOUT_SPLIT, size of the array is <b>rte_ml_model_info::nb_inputs</b>.</p>

<p><b>See also</b></p>
<p>struct rte_ml_dev_info::io_layout</p>
<p>Definition at line <b>448</b> of file <b>rte_mldev.h</b>.</p> <h3>struct <b>rte_ml_buff_seg</b>** output</h3>
<p>Array of buffer segments to hold the inference output data.</p>

<p>When the model supports IO layout RTE_ML_IO_LAYOUT_PACKED, size of the array is 1.</p>

<p>When the model supports IO layout RTE_ML_IO_LAYOUT_SPLIT, size of the array is <b>rte_ml_model_info::nb_outputs</b>.</p>

<p><b>See also</b></p>
<p>struct rte_ml_dev_info::io_layout</p>
<p>Definition at line <b>459</b> of file <b>rte_mldev.h</b>.</p> <h3>uint64_t user_u64</h3>
<p>User data as uint64_t.</p>
<p>Definition at line <b>471</b> of file <b>rte_mldev.h</b>.</p> <h3>void* user_ptr</h3>
<p>User data as void*.</p>
<p>Definition at line <b>473</b> of file <b>rte_mldev.h</b>.</p> <h3>enum <b>rte_ml_op_status</b> status</h3>
<p>Operation status.</p>
<p>Definition at line <b>476</b> of file <b>rte_mldev.h</b>.</p> <h3>uint64_t impl_opaque</h3>
<p>Implementation specific opaque value. An implementation may use this field to hold implementation specific value to share between dequeue and enqueue operation. The application should not modify this field.</p>
<p>Definition at line <b>478</b> of file <b>rte_mldev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

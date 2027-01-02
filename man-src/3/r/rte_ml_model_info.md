---
title: "rte_ml_model_info(3)"
name: "rte_ml_model_info"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_ml_model_info/"
description: "rte_ml_model_info"
---

<p>rte_ml_model_info</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_mldev.h&gt;</code></pre><h3>Data Fields</h3><p>char name [RTE_ML_STR_MAX] char version [RTE_ML_STR_MAX] uint16_t model_id uint16_t device_id enum rte_ml_io_layout io_layout uint16_t min_batches uint16_t max_batches uint32_t nb_inputs const struct rte_ml_io_info * input_info uint32_t nb_outputs const struct rte_ml_io_info * output_info uint64_t wb_size</p><h2>Detailed Description</h2>
<p>Model information structure</p>
<p>Definition at line <b>960</b> of file <b>rte_mldev.h</b>.</p> <h2>Field Documentation</h2> <h3>char name[<b>RTE_ML_STR_MAX</b>]</h3>
<p>Model name.</p>
<p>Definition at line <b>961</b> of file <b>rte_mldev.h</b>.</p> <h3>char version[<b>RTE_ML_STR_MAX</b>]</h3>
<p>Model version</p>
<p>Definition at line <b>963</b> of file <b>rte_mldev.h</b>.</p> <h3>uint16_t model_id</h3>
<p>Model ID</p>
<p>Definition at line <b>965</b> of file <b>rte_mldev.h</b>.</p> <h3>uint16_t device_id</h3>
<p>Device ID</p>
<p>Definition at line <b>967</b> of file <b>rte_mldev.h</b>.</p> <h3>enum <b>rte_ml_io_layout</b> io_layout</h3>
<p>I/O buffer layout for the model</p>
<p>Definition at line <b>969</b> of file <b>rte_mldev.h</b>.</p> <h3>uint16_t min_batches</h3>
<p>Minimum number of batches that the model can process in one inference request</p>
<p>Definition at line <b>971</b> of file <b>rte_mldev.h</b>.</p> <h3>uint16_t max_batches</h3>
<p>Maximum number of batches that the model can process in one inference request</p>
<p>Definition at line <b>975</b> of file <b>rte_mldev.h</b>.</p> <h3>uint32_t nb_inputs</h3>
<p>Number of inputs</p>
<p>Definition at line <b>979</b> of file <b>rte_mldev.h</b>.</p> <h3>const struct <b>rte_ml_io_info</b>* input_info</h3>
<p>Input info array. Array size is equal to nb_inputs</p>
<p>Definition at line <b>981</b> of file <b>rte_mldev.h</b>.</p> <h3>uint32_t nb_outputs</h3>
<p>Number of outputs</p>
<p>Definition at line <b>983</b> of file <b>rte_mldev.h</b>.</p> <h3>const struct <b>rte_ml_io_info</b>* output_info</h3>
<p>Output info array. Array size is equal to nb_output</p>
<p>Definition at line <b>985</b> of file <b>rte_mldev.h</b>.</p> <h3>uint64_t wb_size</h3>
<p>Size of model weights and bias</p>
<p>Definition at line <b>987</b> of file <b>rte_mldev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

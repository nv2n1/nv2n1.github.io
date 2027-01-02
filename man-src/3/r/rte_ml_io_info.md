---
title: "rte_ml_io_info(3)"
name: "rte_ml_io_info"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_ml_io_info/"
description: "rte_ml_io_info"
---

<p>rte_ml_io_info</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_mldev.h&gt;</code></pre><h3>Data Fields</h3><p>char name [RTE_ML_STR_MAX] uint32_t nb_dims uint32_t * shape enum rte_ml_io_type type uint64_t nb_elements uint64_t size float scale int64_t zero_point</p><h2>Detailed Description</h2>
<p>Input and output data information structure</p>

<p>Specifies the type and shape of input and output data.</p>
<p>Definition at line <b>938</b> of file <b>rte_mldev.h</b>.</p> <h2>Field Documentation</h2> <h3>char name[<b>RTE_ML_STR_MAX</b>]</h3>
<p>Name of data</p>
<p>Definition at line <b>939</b> of file <b>rte_mldev.h</b>.</p> <h3>uint32_t nb_dims</h3>
<p>Number of dimensions in shape</p>
<p>Definition at line <b>941</b> of file <b>rte_mldev.h</b>.</p> <h3>uint32_t* shape</h3>
<p>Shape of the tensor for <b>rte_ml_model_info::min_batches</b> of the model.</p>
<p>Definition at line <b>943</b> of file <b>rte_mldev.h</b>.</p> <h3>enum <b>rte_ml_io_type</b> type</h3>
<p>Type of data</p>
<p><b>See also</b></p>
<p>enum <b>rte_ml_io_type</b></p>
<p>Definition at line <b>945</b> of file <b>rte_mldev.h</b>.</p> <h3>uint64_t nb_elements</h3>
<p>Number of elements in tensor</p>
<p>Definition at line <b>949</b> of file <b>rte_mldev.h</b>.</p> <h3>uint64_t size</h3>
<p>Size of tensor in bytes</p>
<p>Definition at line <b>951</b> of file <b>rte_mldev.h</b>.</p> <h3>float scale</h3>
<p>Scale factor</p>
<p>Definition at line <b>953</b> of file <b>rte_mldev.h</b>.</p> <h3>int64_t zero_point</h3>
<p>Zero point</p>
<p>Definition at line <b>955</b> of file <b>rte_mldev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

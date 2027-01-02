---
title: "rte_ml_dev_config(3)"
name: "rte_ml_dev_config"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_ml_dev_config/"
description: "rte_ml_dev_config"
---

<p>rte_ml_dev_config</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_mldev.h&gt;</code></pre><h3>Data Fields</h3><p>int socket_id uint16_t nb_models uint16_t nb_queue_pairs</p><h2>Detailed Description</h2>
<p>ML device configuration structure</p>
<p>Definition at line <b>259</b> of file <b>rte_mldev.h</b>.</p> <h2>Field Documentation</h2> <h3>int socket_id</h3>
<p>Socket to allocate resources on.</p>
<p>Definition at line <b>260</b> of file <b>rte_mldev.h</b>.</p> <h3>uint16_t nb_models</h3>
<p>Number of models to be loaded on the device. This value cannot exceed the max_models which is previously provided in struct <b>rte_ml_dev_info::max_models</b></p>
<p>Definition at line <b>262</b> of file <b>rte_mldev.h</b>.</p> <h3>uint16_t nb_queue_pairs</h3>
<p>Number of queue pairs to configure on this device. This value cannot exceed the max_models which is previously provided in struct <b>rte_ml_dev_info::max_queue_pairs</b></p>
<p>Definition at line <b>267</b> of file <b>rte_mldev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

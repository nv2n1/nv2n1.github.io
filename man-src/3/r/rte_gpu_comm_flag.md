---
title: "rte_gpu_comm_flag(3)"
name: "rte_gpu_comm_flag"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_gpu_comm_flag/"
description: "rte_gpu_comm_flag"
---

<p>rte_gpu_comm_flag</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_gpudev.h&gt;</code></pre><h3>Data Fields</h3><p>uint16_t dev_id uint32_t * ptr enum rte_gpu_comm_flag_type mtype</p><h2>Detailed Description</h2>
<p>Communication flag to coordinate CPU with the device.</p>
<p>Definition at line <b>87</b> of file <b>rte_gpudev.h</b>.</p> <h2>Field Documentation</h2> <h3>uint16_t dev_id</h3>
<p>Device that will use the device flag.</p>
<p>Definition at line <b>89</b> of file <b>rte_gpudev.h</b>.</p> <h3>uint32_t* ptr</h3>
<p>Pointer to flag memory area.</p>
<p>Definition at line <b>91</b> of file <b>rte_gpudev.h</b>.</p> <h3>enum <b>rte_gpu_comm_flag_type</b> mtype</h3>
<p>Type of memory used to allocate the flag.</p>
<p>Definition at line <b>93</b> of file <b>rte_gpudev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

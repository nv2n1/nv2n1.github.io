---
title: "rte_gpu_comm_list(3)"
name: "rte_gpu_comm_list"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_gpu_comm_list/"
description: "rte_gpu_comm_list"
---

<p>rte_gpu_comm_list</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_gpudev.h&gt;</code></pre><h3>Data Fields</h3><p>uint16_t dev_id struct rte_mbuf ** mbufs struct rte_gpu_comm_pkt * pkt_list uint32_t num_pkts enum rte_gpu_comm_list_status * status_h enum rte_gpu_comm_list_status * status_d</p><h2>Detailed Description</h2>
<p>Communication list holding a number of lists of packets each having a status flag.</p>
<p>Definition at line <b>120</b> of file <b>rte_gpudev.h</b>.</p> <h2>Field Documentation</h2> <h3>uint16_t dev_id</h3>
<p>Device that will use the communication list.</p>
<p>Definition at line <b>122</b> of file <b>rte_gpudev.h</b>.</p> <h3>struct <b>rte_mbuf</b>** mbufs</h3>
<p>List of mbufs populated by the CPU with a set of mbufs.</p>
<p>Definition at line <b>124</b> of file <b>rte_gpudev.h</b>.</p> <h3>struct <b>rte_gpu_comm_pkt</b>* pkt_list</h3>
<p>List of packets populated by the CPU with a set of mbufs info.</p>
<p>Definition at line <b>126</b> of file <b>rte_gpudev.h</b>.</p> <h3>uint32_t num_pkts</h3>
<p>Number of packets in the list.</p>
<p>Definition at line <b>128</b> of file <b>rte_gpudev.h</b>.</p> <h3>enum <b>rte_gpu_comm_list_status</b>* status_h</h3>
<p>Status of the list. CPU pointer.</p>
<p>Definition at line <b>130</b> of file <b>rte_gpudev.h</b>.</p> <h3>enum <b>rte_gpu_comm_list_status</b>* status_d</h3>
<p>Status of the list. GPU pointer.</p>
<p>Definition at line <b>132</b> of file <b>rte_gpudev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

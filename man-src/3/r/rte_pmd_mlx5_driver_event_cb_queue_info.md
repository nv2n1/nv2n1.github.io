---
title: "rte_pmd_mlx5_driver_event_cb_queue_info(3)"
name: "rte_pmd_mlx5_driver_event_cb_queue_info"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_pmd_mlx5_driver_event_cb_queue_info/"
description: "rte_pmd_mlx5_driver_event_cb_queue_info"
---

<p>rte_pmd_mlx5_driver_event_cb_queue_info</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_pmd_mlx5.h&gt;</code></pre><h3>Data Fields</h3><p>uint16_t dpdk_queue_id uint32_t hw_queue_id const char * queue_info</p><h2>Detailed Description</h2>
<p>Information about the queue for which driver event is being called.</p>
<p>Definition at line <b>436</b> of file <b>rte_pmd_mlx5.h</b>.</p> <h2>Field Documentation</h2> <h3>uint16_t dpdk_queue_id</h3>
<p>DPDK queue index.</p>
<p>Definition at line <b>438</b> of file <b>rte_pmd_mlx5.h</b>.</p> <h3>uint32_t hw_queue_id</h3>
<p>HW queue identifier (DevX object ID).</p>
<p>Definition at line <b>440</b> of file <b>rte_pmd_mlx5.h</b>.</p> <h3>const char* queue_info</h3>
<p>Low-level HW configuration of the port related to the queue. This configuration is presented as a string with &quot;key=value&quot; pairs, separated by commas. This string is owned by mlx5 PMD and should not be freed by the user, and should be copied to the memory owned by the user.</p>

<p>For RTE_PMD_MLX5_DRIVER_EVENT_CB_TYPE_RXQ_CREATE this will contain:</p>

<ul> <li>lro_timeout - Configured timeout of LRO session in microseconds. Set to 0 if LRO is not configured.</li> <li>max_lro_msg_size - Maximum size of a single LRO message. Provided in granularity of 256 bytes. Set to 0 if LRO is not configured.</li> <li>td - Identifier of transport domain allocated from HW (DevX object ID).</li> <li>lbpk - Set to 1 if loopback is enabled on the given queue</li>
</ul>
<p>For all other events, this field will be set to NULL.</p>
<p>Definition at line <b>460</b> of file <b>rte_pmd_mlx5.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

---
title: "rte_pmd_mlx5_driver_event_cb_info(3)"
name: "rte_pmd_mlx5_driver_event_cb_info"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_pmd_mlx5_driver_event_cb_info/"
description: "rte_pmd_mlx5_driver_event_cb_info"
---

<p>rte_pmd_mlx5_driver_event_cb_info</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_pmd_mlx5.h&gt;</code></pre><h3>Data Fields</h3><p>enum rte_pmd_mlx5_driver_event_cb_type event</p><h2>Detailed Description</h2>
<p>Information related to a driver event.</p>
<p>Definition at line <b>464</b> of file <b>rte_pmd_mlx5.h</b>.</p> <h2>Field Documentation</h2> <h3>enum <b>rte_pmd_mlx5_driver_event_cb_type</b> event</h3>
<p>Type of the driver event for which the callback is called.</p>
<p>Definition at line <b>466</b> of file <b>rte_pmd_mlx5.h</b>.</p> <h3>struct <b>rte_pmd_mlx5_driver_event_cb_queue_info</b> queue</h3>
<p>Information about the queue for which driver event is being called.</p>

<p>This union variant is valid for the following events:</p>

<ul> <li>RTE_PMD_MLX5_DRIVER_EVENT_CB_TYPE_RXQ_CREATE</li> <li>RTE_PMD_MLX5_DRIVER_EVENT_CB_TYPE_RXQ_DESTROY</li> <li>RTE_PMD_MLX5_DRIVER_EVENT_CB_TYPE_TXQ_CREATE</li> <li>RTE_PMD_MLX5_DRIVER_EVENT_CB_TYPE_TXQ_DESTROY</li>
</ul>
<p>Definition at line <b>478</b> of file <b>rte_pmd_mlx5.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

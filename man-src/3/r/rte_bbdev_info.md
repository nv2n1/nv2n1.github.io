---
title: "rte_bbdev_info(3)"
name: "rte_bbdev_info"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_bbdev_info/"
description: "rte_bbdev_info"
---

<p>rte_bbdev_info</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_bbdev.h&gt;</code></pre><h3>Data Fields</h3><p>int socket_id const char * dev_name const struct rte_device * device uint16_t num_queues bool started struct rte_bbdev_driver_info drv</p><h2>Detailed Description</h2>
<p>Device information structure used by an application to discover a devices capabilities and current configuration</p>
<p>Definition at line <b>373</b> of file <b>rte_bbdev.h</b>.</p> <h2>Field Documentation</h2> <h3>int socket_id</h3>
<p>NUMA socket that device is on</p>
<p>Definition at line <b>374</b> of file <b>rte_bbdev.h</b>.</p> <h3>const char* dev_name</h3>
<p>Unique device name</p>
<p>Definition at line <b>375</b> of file <b>rte_bbdev.h</b>.</p> <h3>const struct rte_device* device</h3>
<p>Device Information</p>
<p>Definition at line <b>376</b> of file <b>rte_bbdev.h</b>.</p> <h3>uint16_t num_queues</h3>
<p>Number of queues currently configured</p>
<p>Definition at line <b>377</b> of file <b>rte_bbdev.h</b>.</p> <h3>bool started</h3>
<p>Set if device is currently started</p>
<p>Definition at line <b>378</b> of file <b>rte_bbdev.h</b>.</p> <h3>struct <b>rte_bbdev_driver_info</b> drv</h3>
<p>Info from device driver</p>
<p>Definition at line <b>379</b> of file <b>rte_bbdev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

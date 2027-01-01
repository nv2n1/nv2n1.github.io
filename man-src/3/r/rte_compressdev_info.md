---
title: "rte_compressdev_info(3)"
name: "rte_compressdev_info"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_compressdev_info/"
description: "rte_compressdev_info"
---

<p>rte_compressdev_info</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_compressdev.h&gt;</code></pre><h3>Data Fields</h3><p>const char * driver_name uint64_t feature_flags const struct rte_compressdev_capabilities * capabilities uint16_t max_nb_queue_pairs</p><h2>Detailed Description</h2>
<p>comp device information</p>
<p>Definition at line <b>94</b> of file <b>rte_compressdev.h</b>.</p> <h2>Field Documentation</h2> <h3>const char* driver_name</h3>
<p>Driver name.</p>
<p>Definition at line <b>95</b> of file <b>rte_compressdev.h</b>.</p> <h3>uint64_t feature_flags</h3>
<p>Feature flags</p>
<p>Definition at line <b>96</b> of file <b>rte_compressdev.h</b>.</p> <h3>const struct <b>rte_compressdev_capabilities</b>* capabilities</h3>
<p>Array of devices supported capabilities</p>
<p>Definition at line <b>97</b> of file <b>rte_compressdev.h</b>.</p> <h3>uint16_t max_nb_queue_pairs</h3>
<p>Maximum number of queues pairs supported by device. (If 0, there is no limit in maximum number of queue pairs)</p>
<p>Definition at line <b>99</b> of file <b>rte_compressdev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

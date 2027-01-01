---
title: "rte_compressdev_data(3)"
name: "rte_compressdev_data"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_compressdev_data/"
description: "rte_compressdev_data"
---

<p>rte_compressdev_data</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_compressdev_internal.h&gt;</code></pre><h3>Data Fields</h3><p>uint8_t dev_id int socket_id char name [RTE_COMPRESSDEV_NAME_MAX_LEN] __extension__ uint8_t dev_started: 1 void ** queue_pairs uint16_t nb_queue_pairs void * dev_private</p><h2>Detailed Description</h2>
<p>The data part, with no function pointers, associated with each device.</p>

<p>This structure is safe to place in shared memory to be common among different processes in a multi-process configuration.</p>
<p>Definition at line <b>99</b> of file <b>rte_compressdev_internal.h</b>.</p> <h2>Field Documentation</h2> <h3>uint8_t dev_id</h3>
<p>Compress device identifier</p>
<p>Definition at line <b>100</b> of file <b>rte_compressdev_internal.h</b>.</p> <h3>int socket_id</h3>
<p>Socket identifier where memory is allocated</p>
<p>Definition at line <b>102</b> of file <b>rte_compressdev_internal.h</b>.</p> <h3>char name[RTE_COMPRESSDEV_NAME_MAX_LEN]</h3>
<p>Unique identifier name</p>
<p>Definition at line <b>104</b> of file <b>rte_compressdev_internal.h</b>.</p> <h3>__extension__ uint8_t dev_started</h3>
<p>Device state: STARTED(1)/STOPPED(0)</p>
<p>Definition at line <b>108</b> of file <b>rte_compressdev_internal.h</b>.</p> <h3>void** queue_pairs</h3>
<p>Array of pointers to queue pairs.</p>
<p>Definition at line <b>111</b> of file <b>rte_compressdev_internal.h</b>.</p> <h3>uint16_t nb_queue_pairs</h3>
<p>Number of device queue pairs</p>
<p>Definition at line <b>113</b> of file <b>rte_compressdev_internal.h</b>.</p> <h3>void* dev_private</h3>
<p>PMD-specific private data</p>
<p>Definition at line <b>116</b> of file <b>rte_compressdev_internal.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

---
title: "rte_compressdev_config(3)"
name: "rte_compressdev_config"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_compressdev_config/"
description: "rte_compressdev_config"
---

<p>rte_compressdev_config</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_compressdev.h&gt;</code></pre><h3>Data Fields</h3><p>int socket_id uint16_t nb_queue_pairs uint16_t max_nb_priv_xforms uint16_t max_nb_streams</p><h2>Detailed Description</h2>
<p>Compress device configuration structure</p>
<p>Definition at line <b>185</b> of file <b>rte_compressdev.h</b>.</p> <h2>Field Documentation</h2> <h3>int socket_id</h3>
<p>Socket on which to allocate resources</p>
<p>Definition at line <b>186</b> of file <b>rte_compressdev.h</b>.</p> <h3>uint16_t nb_queue_pairs</h3>
<p>Total number of queue pairs to configure on a device</p>
<p>Definition at line <b>188</b> of file <b>rte_compressdev.h</b>.</p> <h3>uint16_t max_nb_priv_xforms</h3>
<p>Max number of private_xforms which will be created on the device</p>
<p>Definition at line <b>190</b> of file <b>rte_compressdev.h</b>.</p> <h3>uint16_t max_nb_streams</h3>
<p>Max number of streams which will be created on the device</p>
<p>Definition at line <b>192</b> of file <b>rte_compressdev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

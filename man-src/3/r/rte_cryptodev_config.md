---
title: "rte_cryptodev_config(3)"
name: "rte_cryptodev_config"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_cryptodev_config/"
description: "rte_cryptodev_config"
---

<p>rte_cryptodev_config</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_cryptodev.h&gt;</code></pre><h3>Data Fields</h3><p>int socket_id uint16_t nb_queue_pairs uint64_t ff_disable</p><h2>Detailed Description</h2>
<p>Crypto device configuration structure</p>
<p>Definition at line <b>804</b> of file <b>rte_cryptodev.h</b>.</p> <h2>Field Documentation</h2> <h3>int socket_id</h3>
<p>Socket to allocate resources on</p>
<p>Definition at line <b>805</b> of file <b>rte_cryptodev.h</b>.</p> <h3>uint16_t nb_queue_pairs</h3>
<p>Number of queue pairs to configure on device</p>
<p>Definition at line <b>806</b> of file <b>rte_cryptodev.h</b>.</p> <h3>uint64_t ff_disable</h3>
<p>Feature flags to be disabled. Only the following features are allowed to be disabled,</p>
<ul> <li>RTE_CRYPTODEV_FF_SYMMETRIC_CRYPTO</li> <li>RTE_CRYPTODEV_FF_ASYMMETRIC_CRYPTO</li> <li>RTE_CRYTPODEV_FF_SECURITY</li>
</ul>
<p>Definition at line <b>808</b> of file <b>rte_cryptodev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

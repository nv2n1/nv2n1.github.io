---
title: "rte_cryptodev_qp_conf(3)"
name: "rte_cryptodev_qp_conf"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_cryptodev_qp_conf/"
description: "rte_cryptodev_qp_conf"
---

<p>rte_cryptodev_qp_conf</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_cryptodev.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t nb_descriptors struct rte_mempool * mp_session uint8_t priority</p><h2>Detailed Description</h2>
<p>Crypto device queue pair configuration structure.</p>
<p>Definition at line <b>661</b> of file <b>rte_cryptodev.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t nb_descriptors</h3>
<p>Number of descriptors per queue pair</p>
<p>Definition at line <b>662</b> of file <b>rte_cryptodev.h</b>.</p> <h3>struct <b>rte_mempool</b>* mp_session</h3>
<p>The mempool for creating session in sessionless mode</p>
<p>Definition at line <b>663</b> of file <b>rte_cryptodev.h</b>.</p> <h3>uint8_t priority</h3>
<p>Priority for this queue pair relative to other queue pairs.</p>

<p>The requested priority should in the range of [<b>RTE_CRYPTODEV_QP_PRIORITY_HIGHEST</b>, <b>RTE_CRYPTODEV_QP_PRIORITY_LOWEST</b>]. The implementation may normalize the requested priority to device supported priority value.</p>
<p>Definition at line <b>665</b> of file <b>rte_cryptodev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

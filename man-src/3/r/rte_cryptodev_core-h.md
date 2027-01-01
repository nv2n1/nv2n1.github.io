---
title: "rte_cryptodev_core.h(3)"
name: "rte_cryptodev_core-h"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_cryptodev_core-h/"
description: "rte_cryptodev_core.h"
---

<p>rte_cryptodev_core.h</p> <h2>SYNOPSIS</h2>
<h3>Typedefs</h3><pre><code>typedef uint16_t(* dequeue_pkt_burst_t) (void *qp, struct rte_crypto_op **ops, uint16_t nb_ops)
typedef uint16_t(* enqueue_pkt_burst_t) (void *qp, struct rte_crypto_op **ops, uint16_t nb_ops)
typedef uint32_t(* crypto_qp_depth_used_t) (void *qp)</code></pre><h3>Variables</h3><p>struct rte_cryptodev * rte_cryptodevs</p><h2>Detailed Description</h2>
<p>RTE Crypto Device internal header.</p>

<p>This header contains internal data types. But they are still part of the public API because they are used by inline functions in the published API.</p>

<p>Applications should not use these directly.</p>
<p>Definition in file <b>rte_cryptodev_core.h</b>.</p> <h2>Typedef Documentation</h2> <h3><b>typedef</b> uint16_t(* dequeue_pkt_burst_t) (void *qp, struct <b>rte_crypto_op</b> **ops, uint16_t nb_ops)</h3>
<p>Dequeue processed packets from queue pair of a device.</p>
<p>Definition at line <b>19</b> of file <b>rte_cryptodev_core.h</b>.</p> <h3><b>typedef</b> uint16_t(* enqueue_pkt_burst_t) (void *qp, struct <b>rte_crypto_op</b> **ops, uint16_t nb_ops)</h3>
<p>Enqueue packets for processing on queue pair of a device.</p>
<p>Definition at line <b>23</b> of file <b>rte_cryptodev_core.h</b>.</p> <h3><b>typedef</b> uint32_t(* crypto_qp_depth_used_t) (void *qp)</h3>
<p>Get used descriptor depth in a queue pair of a device.</p>
<p>Definition at line <b>27</b> of file <b>rte_cryptodev_core.h</b>.</p> <h2>Variable Documentation</h2> <h3>struct rte_cryptodev* rte_cryptodevs [extern]</h3>
<p>The pool of rte_cryptodev structures.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

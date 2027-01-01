---
title: "rte_cryptodev_cb(3)"
name: "rte_cryptodev_cb"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_cryptodev_cb/"
description: "rte_cryptodev_cb"
---

<p>rte_cryptodev_cb</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_cryptodev.h&gt;</code></pre><h3>Data Fields</h3><p>struct rte_cryptodev_cb * next rte_cryptodev_callback_fn fn void * arg</p><h2>Detailed Description</h2>
<p>Structure used to hold information about the callbacks to be called for a queue pair on enqueue/dequeue.</p>
<p>Definition at line <b>1058</b> of file <b>rte_cryptodev.h</b>.</p> <h2>Field Documentation</h2> <h3>struct <b>rte_cryptodev_cb</b>* next</h3>
<p>Pointer to next callback</p>
<p>Definition at line <b>1059</b> of file <b>rte_cryptodev.h</b>.</p> <h3><b>rte_cryptodev_callback_fn</b> fn</h3>
<p>Pointer to callback function</p>
<p>Definition at line <b>1061</b> of file <b>rte_cryptodev.h</b>.</p> <h3>void* arg</h3>
<p>Pointer to argument</p>
<p>Definition at line <b>1063</b> of file <b>rte_cryptodev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

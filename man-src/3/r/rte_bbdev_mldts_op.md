---
title: "rte_bbdev_mldts_op(3)"
name: "rte_bbdev_mldts_op"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_bbdev_mldts_op/"
description: "rte_bbdev_mldts_op"
---

<p>rte_bbdev_mldts_op</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_bbdev_op.h&gt;</code></pre><h3>Data Fields</h3><p>int status struct rte_mempool * mempool void * opaque_data struct rte_bbdev_op_mldts mldts</p><h2>Detailed Description</h2>
<p>Structure specifying a single mldts operation</p>
<p>Definition at line <b>995</b> of file <b>rte_bbdev_op.h</b>.</p> <h2>Field Documentation</h2> <h3>int status</h3>
<p>Status of operation that was performed.</p>
<p>Definition at line <b>997</b> of file <b>rte_bbdev_op.h</b>.</p> <h3>struct <b>rte_mempool</b>* mempool</h3>
<p>Mempool which op instance is in.</p>
<p>Definition at line <b>999</b> of file <b>rte_bbdev_op.h</b>.</p> <h3>void* opaque_data</h3>
<p>Opaque pointer for user data.</p>
<p>Definition at line <b>1001</b> of file <b>rte_bbdev_op.h</b>.</p> <h3>struct <b>rte_bbdev_op_mldts</b> mldts</h3>
<p>Contains turbo decoder specific parameters.</p>
<p>Definition at line <b>1003</b> of file <b>rte_bbdev_op.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

---
title: "rte_crypto_asym_op(3)"
name: "rte_crypto_asym_op"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_crypto_asym_op/"
description: "rte_crypto_asym_op"
---

<p>rte_crypto_asym_op</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_crypto_asym.h&gt;</code></pre><h3>Data Fields</h3><p>uint16_t flags</p><h2>Detailed Description</h2>
<p>Asymmetric Cryptographic Operation.</p>

<p>Structure describing asymmetric crypto operation params.</p>
<p>Definition at line <b>1096</b> of file <b>rte_crypto_asym.h</b>.</p> <h2>Field Documentation</h2> <h3>struct rte_cryptodev_asym_session* session</h3>
<p>Handle for the initialised session context</p>
<p>Definition at line <b>1098</b> of file <b>rte_crypto_asym.h</b>.</p> <h3>struct <b>rte_crypto_asym_xform</b>* xform</h3>
<p>Session-less API crypto operation parameters</p>
<p>Definition at line <b>1100</b> of file <b>rte_crypto_asym.h</b>.</p> <h3>uint16_t flags</h3>
<p>Asymmetric crypto operation flags. Please refer to the RTE_CRYPTO_ASYM_FLAG_*.</p>
<p>Definition at line <b>1118</b> of file <b>rte_crypto_asym.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

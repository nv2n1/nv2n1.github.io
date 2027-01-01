---
title: "rte_crypto_eddsa_op_param(3)"
name: "rte_crypto_eddsa_op_param"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_crypto_eddsa_op_param/"
description: "rte_crypto_eddsa_op_param"
---

<p>rte_crypto_eddsa_op_param</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_crypto_asym.h&gt;</code></pre><h3>Data Fields</h3><p>enum rte_crypto_asym_op_type op_type rte_crypto_param message rte_crypto_param context enum rte_crypto_edward_instance instance rte_crypto_uint sign</p><h2>Detailed Description</h2>
<p>EdDSA operation params</p>
<p>Definition at line <b>635</b> of file <b>rte_crypto_asym.h</b>.</p> <h2>Field Documentation</h2> <h3>enum <b>rte_crypto_asym_op_type</b> op_type</h3>
<p>Signature generation or verification</p>
<p>Definition at line <b>636</b> of file <b>rte_crypto_asym.h</b>.</p> <h3><b>rte_crypto_param</b> message</h3>
<p>Input message digest to be signed or verified</p>
<p>Definition at line <b>639</b> of file <b>rte_crypto_asym.h</b>.</p> <h3><b>rte_crypto_param</b> context</h3>
<p>Context value for the sign op. Must not be empty for Ed25519ctx instance.</p>
<p>Definition at line <b>642</b> of file <b>rte_crypto_asym.h</b>.</p> <h3>enum <b>rte_crypto_edward_instance</b> instance</h3>
<p>Type of Edwards curve.</p>
<p>Definition at line <b>647</b> of file <b>rte_crypto_asym.h</b>.</p> <h3><b>rte_crypto_uint</b> sign</h3>
<p>Edward curve signature output : for signature generation input : for signature verification</p>
<p>Definition at line <b>650</b> of file <b>rte_crypto_asym.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

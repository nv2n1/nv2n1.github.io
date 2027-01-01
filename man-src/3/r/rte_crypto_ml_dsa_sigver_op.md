---
title: "rte_crypto_ml_dsa_sigver_op(3)"
name: "rte_crypto_ml_dsa_sigver_op"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_crypto_ml_dsa_sigver_op/"
description: "rte_crypto_ml_dsa_sigver_op"
---

<p>rte_crypto_ml_dsa_sigver_op</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_crypto_asym.h&gt;</code></pre><h3>Data Fields</h3><p>rte_crypto_param pubkey rte_crypto_param message rte_crypto_param sign rte_crypto_param mu rte_crypto_param ctx enum rte_crypto_auth_algorithm hash</p><h2>Detailed Description</h2>
<p>PQC ML-DSA SIGVER op</p>

<p>Parameters for PQC ML-DSA verify operation</p>
<p>Definition at line <b>1017</b> of file <b>rte_crypto_asym.h</b>.</p> <h2>Field Documentation</h2> <h3><b>rte_crypto_param</b> pubkey</h3>
<p>The public key to verify signature.</p>
<p>Definition at line <b>1018</b> of file <b>rte_crypto_asym.h</b>.</p> <h3><b>rte_crypto_param</b> message</h3>
<p>The message used to verify signature.</p>
<p>Definition at line <b>1021</b> of file <b>rte_crypto_asym.h</b>.</p> <h3><b>rte_crypto_param</b> sign</h3>
<p>The signature to verify.</p>
<p>Definition at line <b>1024</b> of file <b>rte_crypto_asym.h</b>.</p> <h3><b>rte_crypto_param</b> mu</h3>
<p>The mu used to generate signature.</p>
<p>Definition at line <b>1027</b> of file <b>rte_crypto_asym.h</b>.</p> <h3><b>rte_crypto_param</b> ctx</h3>
<p>The context key to generate signature.</p>
<p>Definition at line <b>1030</b> of file <b>rte_crypto_asym.h</b>.</p> <h3>enum <b>rte_crypto_auth_algorithm</b> hash</h3>
<p>Hash function to generate signature.</p>
<p>Definition at line <b>1033</b> of file <b>rte_crypto_asym.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

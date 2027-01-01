---
title: "rte_crypto_ml_kem_keyver_op(3)"
name: "rte_crypto_ml_kem_keyver_op"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_crypto_ml_kem_keyver_op/"
description: "rte_crypto_ml_kem_keyver_op"
---

<p>rte_crypto_ml_kem_keyver_op</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_crypto_asym.h&gt;</code></pre><h3>Data Fields</h3><p>enum rte_crypto_ml_kem_op_type op rte_crypto_param key</p><h2>Detailed Description</h2>
<p>PQC ML-KEM KEYVER op</p>

<p>Parameters for PQC ML-KEM key verification operation</p>
<p>Definition at line <b>840</b> of file <b>rte_crypto_asym.h</b>.</p> <h2>Field Documentation</h2> <h3>enum <b>rte_crypto_ml_kem_op_type</b> op</h3>
<p>Op associated with key to be verified is one of below:</p>
<ul> <li>Encapsulation op</li> <li>Decapsulation op</li>
</ul>
<p>Definition at line <b>841</b> of file <b>rte_crypto_asym.h</b>.</p> <h3><b>rte_crypto_param</b> key</h3>
<p>KEM key to check.</p>
<ul> <li>ek in case of encapsulation op.</li> <li>dk in case of decapsulation op.</li>
</ul>
<p>Definition at line <b>848</b> of file <b>rte_crypto_asym.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

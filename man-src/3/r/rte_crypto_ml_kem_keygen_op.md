---
title: "rte_crypto_ml_kem_keygen_op(3)"
name: "rte_crypto_ml_kem_keygen_op"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_crypto_ml_kem_keygen_op/"
description: "rte_crypto_ml_kem_keygen_op"
---

<p>rte_crypto_ml_kem_keygen_op</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_crypto_asym.h&gt;</code></pre><h3>Data Fields</h3><p>rte_crypto_param d rte_crypto_param z rte_crypto_param ek rte_crypto_param dk</p><h2>Detailed Description</h2>
<p>PQC ML-KEM KEYGEN op</p>

<p>Parameters for PQC ML-KEM key generation operation</p>
<p>Definition at line <b>813</b> of file <b>rte_crypto_asym.h</b>.</p> <h2>Field Documentation</h2> <h3><b>rte_crypto_param</b> d</h3>
<p>The seed d value (of 32 bytes in length) to generate key pair.</p>
<p>Definition at line <b>814</b> of file <b>rte_crypto_asym.h</b>.</p> <h3><b>rte_crypto_param</b> z</h3>
<p>The seed z value (of 32 bytes in length) to generate key pair.</p>
<p>Definition at line <b>817</b> of file <b>rte_crypto_asym.h</b>.</p> <h3><b>rte_crypto_param</b> ek</h3>
<p>Pointer to output data</p>
<ul> <li>The computed encapsulation key.</li> <li>Refer <b>rte_crypto_ml_kem_pubkey_size</b><b> for size of buffer.</b></li>
</ul>
<p>Definition at line <b>820</b> of file <b>rte_crypto_asym.h</b>.</p> <h3><b>rte_crypto_param</b> dk</h3>
<p>Pointer to output data</p>
<ul> <li>The computed decapsulation key.</li> <li>Refer rte_crypto_ml_kem_privkey_size for size of buffer.</li>
</ul>
<p>Definition at line <b>827</b> of file <b>rte_crypto_asym.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

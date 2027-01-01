---
title: "rte_crypto_dh_op_param(3)"
name: "rte_crypto_dh_op_param"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_crypto_dh_op_param/"
description: "rte_crypto_dh_op_param"
---

<p>rte_crypto_dh_op_param</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_crypto_asym.h&gt;</code></pre><h3>Data Fields</h3><p>enum rte_crypto_asym_ke_type ke_type rte_crypto_uint priv_key rte_crypto_uint pub_key rte_crypto_uint shared_secret</p><h2>Detailed Description</h2>
<p>Diffie-Hellman Operations params.</p>
<p><b>Note</b></p>
<p>:</p>
<p>Definition at line <b>503</b> of file <b>rte_crypto_asym.h</b>.</p> <h2>Field Documentation</h2> <h3>enum <b>rte_crypto_asym_ke_type</b> ke_type</h3>
<p>Key exchange operation type</p>
<p>Definition at line <b>504</b> of file <b>rte_crypto_asym.h</b>.</p> <h3><b>rte_crypto_uint</b> priv_key</h3>
<p>Output - generated private key when ke_type is RTE_CRYPTO_ASYM_KE_PRIV_KEY_GENERATE.</p>

<p>Input - private key when ke_type is one of: RTE_CRYPTO_ASYM_KE_PUB_KEY_GENERATE, RTE_CRYPTO_ASYM_KE_SHARED_SECRET_COMPUTE.</p>

<p>In case priv_key.length is 0 and ke_type is set with RTE_CRYPTO_ASYM_KE_PUB_KEY_GENERATE, CSRNG capable device will generate a private key and use it for public key generation.</p>
<p>Definition at line <b>506</b> of file <b>rte_crypto_asym.h</b>.</p> <h3><b>rte_crypto_uint</b> pub_key</h3>
<p>Output - generated public key when ke_type is RTE_CRYPTO_ASYM_KE_PUB_KEY_GENERATE.</p>

<p>Input - peer's public key when ke_type is RTE_CRYPTO_ASYM_KE_SHARED_SECRET_COMPUTE.</p>
<p>Definition at line <b>520</b> of file <b>rte_crypto_asym.h</b>.</p> <h3><b>rte_crypto_uint</b> shared_secret</h3>
<p>Output - calculated shared secret when ke_type is RTE_CRYPTO_ASYM_KE_SHARED_SECRET_COMPUTE.</p>
<p>Definition at line <b>528</b> of file <b>rte_crypto_asym.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

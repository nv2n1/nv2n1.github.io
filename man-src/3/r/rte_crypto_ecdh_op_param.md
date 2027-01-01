---
title: "rte_crypto_ecdh_op_param(3)"
name: "rte_crypto_ecdh_op_param"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_crypto_ecdh_op_param/"
description: "rte_crypto_ecdh_op_param"
---

<p>rte_crypto_ecdh_op_param</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_crypto_asym.h&gt;</code></pre><h3>Data Fields</h3><p>enum rte_crypto_asym_ke_type ke_type rte_crypto_uint priv_key struct rte_crypto_ec_point pub_key struct rte_crypto_ec_point shared_secret</p><h2>Detailed Description</h2>
<p>Elliptic Curve Diffie-Hellman Operations params.</p>
<p>Definition at line <b>538</b> of file <b>rte_crypto_asym.h</b>.</p> <h2>Field Documentation</h2> <h3>enum <b>rte_crypto_asym_ke_type</b> ke_type</h3>
<p>Key exchange operation type</p>
<p>Definition at line <b>539</b> of file <b>rte_crypto_asym.h</b>.</p> <h3><b>rte_crypto_uint</b> priv_key</h3>
<p>Output - generated private key when ke_type is RTE_CRYPTO_ASYM_KE_PRIVATE_KEY_GENERATE.</p>

<p>Input - private key when ke_type is one of: RTE_CRYPTO_ASYM_KE_PUBLIC_KEY_GENERATE, RTE_CRYPTO_ASYM_KE_SHARED_SECRET_COMPUTE.</p>

<p>In case priv_key.length is 0 and ke_type is set with RTE_CRYPTO_ASYM_KE_PUBLIC_KEY_GENERATE, CSRNG capable device will generate private key and use it for public key generation.</p>
<p>Definition at line <b>541</b> of file <b>rte_crypto_asym.h</b>.</p> <h3>struct <b>rte_crypto_ec_point</b> pub_key</h3>
<p>Output - generated public key when ke_type is RTE_CRYPTO_ASYM_KE_PUBLIC_KEY_GENERATE.</p>

<p>Input - peer's public key, when ke_type is one of: RTE_CRYPTO_ASYM_KE_SHARED_SECRET_COMPUTE, RTE_CRYPTO_ASYM_KE_EC_PUBLIC_KEY_VERIFY.</p>
<p>Definition at line <b>555</b> of file <b>rte_crypto_asym.h</b>.</p> <h3>struct <b>rte_crypto_ec_point</b> shared_secret</h3>
<p>Output - calculated shared secret when ke_type is RTE_CRYPTO_ASYM_KE_SHARED_SECRET_COMPUTE.</p>
<p>Definition at line <b>564</b> of file <b>rte_crypto_asym.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

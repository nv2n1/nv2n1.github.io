---
title: "rte_crypto_ml_dsa_keygen_op(3)"
name: "rte_crypto_ml_dsa_keygen_op"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_crypto_ml_dsa_keygen_op/"
description: "rte_crypto_ml_dsa_keygen_op"
---

<p>rte_crypto_ml_dsa_keygen_op</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_crypto_asym.h&gt;</code></pre><h3>Data Fields</h3><p>rte_crypto_param seed rte_crypto_param pubkey rte_crypto_param privkey</p><h2>Detailed Description</h2>
<p>PQC ML-DSA KEYGEN op</p>

<p>Parameters for PQC ML-DSA key generation operation</p>
<p>Definition at line <b>961</b> of file <b>rte_crypto_asym.h</b>.</p> <h2>Field Documentation</h2> <h3><b>rte_crypto_param</b> seed</h3>
<p>The random seed (of 32 bytes in length) to generate key pair.</p>
<p>Definition at line <b>962</b> of file <b>rte_crypto_asym.h</b>.</p> <h3><b>rte_crypto_param</b> pubkey</h3>
<p>Pointer to output data</p>
<ul> <li>The computed public key.</li> <li>Refer rte_crypto_ml_dsa_pubkey_size for size of buffer.</li>
</ul>
<p>Definition at line <b>965</b> of file <b>rte_crypto_asym.h</b>.</p> <h3><b>rte_crypto_param</b> privkey</h3>
<p>Pointer to output data</p>
<ul> <li>The computed secret key.</li> <li>Refer rte_crypto_ml_dsa_privkey_size for size of buffer.</li>
</ul>
<p>Definition at line <b>972</b> of file <b>rte_crypto_asym.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

---
title: "rte_crypto_ml_dsa_siggen_op(3)"
name: "rte_crypto_ml_dsa_siggen_op"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_crypto_ml_dsa_siggen_op/"
description: "rte_crypto_ml_dsa_siggen_op"
---

<p>rte_crypto_ml_dsa_siggen_op</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_crypto_asym.h&gt;</code></pre><h3>Data Fields</h3><p>rte_crypto_param message rte_crypto_param mu rte_crypto_param privkey rte_crypto_param seed rte_crypto_param ctx enum rte_crypto_auth_algorithm hash rte_crypto_param sign</p><h2>Detailed Description</h2>
<p>PQC ML-DSA SIGGEN op</p>

<p>Parameters for PQC ML-DSA sign operation</p>
<p>Definition at line <b>985</b> of file <b>rte_crypto_asym.h</b>.</p> <h2>Field Documentation</h2> <h3><b>rte_crypto_param</b> message</h3>
<p>The message to generate signature.</p>
<p>Definition at line <b>986</b> of file <b>rte_crypto_asym.h</b>.</p> <h3><b>rte_crypto_param</b> mu</h3>
<p>The mu to generate signature.</p>
<p>Definition at line <b>989</b> of file <b>rte_crypto_asym.h</b>.</p> <h3><b>rte_crypto_param</b> privkey</h3>
<p>The secret key to generate signature.</p>
<p>Definition at line <b>992</b> of file <b>rte_crypto_asym.h</b>.</p> <h3><b>rte_crypto_param</b> seed</h3>
<p>The seed to generate signature.</p>
<p>Definition at line <b>995</b> of file <b>rte_crypto_asym.h</b>.</p> <h3><b>rte_crypto_param</b> ctx</h3>
<p>The context key to generate signature.</p>
<p>Definition at line <b>998</b> of file <b>rte_crypto_asym.h</b>.</p> <h3>enum <b>rte_crypto_auth_algorithm</b> hash</h3>
<p>Hash function to generate signature.</p>
<p>Definition at line <b>1001</b> of file <b>rte_crypto_asym.h</b>.</p> <h3><b>rte_crypto_param</b> sign</h3>
<p>Pointer to output data</p>
<ul> <li>The computed signature.</li> <li>Refer rte_crypto_ml_dsa_sign_size for size of buffer.</li>
</ul>
<p>Definition at line <b>1004</b> of file <b>rte_crypto_asym.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

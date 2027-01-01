---
title: "rte_crypto_ml_kem_decap_op(3)"
name: "rte_crypto_ml_kem_decap_op"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_crypto_ml_kem_decap_op/"
description: "rte_crypto_ml_kem_decap_op"
---

<p>rte_crypto_ml_kem_decap_op</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_crypto_asym.h&gt;</code></pre><h3>Data Fields</h3><p>rte_crypto_param cipher rte_crypto_param dk rte_crypto_param sk</p><h2>Detailed Description</h2>
<p>PQC ML-KEM DECAP op</p>

<p>Parameters for PQC ML-KEM decapsulation operation</p>
<p>Definition at line <b>887</b> of file <b>rte_crypto_asym.h</b>.</p> <h2>Field Documentation</h2> <h3><b>rte_crypto_param</b> cipher</h3>
<p>The cipher to be decapsulated.</p>
<p>Definition at line <b>888</b> of file <b>rte_crypto_asym.h</b>.</p> <h3><b>rte_crypto_param</b> dk</h3>
<p>The decapsulation key.</p>
<p>Definition at line <b>891</b> of file <b>rte_crypto_asym.h</b>.</p> <h3><b>rte_crypto_param</b> sk</h3>
<p>Pointer to output data</p>
<dl> 
<dt>•</dt> 
<dd>The computed shared secret key (32 bytes).</dd>
</dl>
<p>Definition at line <b>894</b> of file <b>rte_crypto_asym.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

---
title: "rte_crypto_ml_kem_encap_op(3)"
name: "rte_crypto_ml_kem_encap_op"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_crypto_ml_kem_encap_op/"
description: "rte_crypto_ml_kem_encap_op"
---

<p>rte_crypto_ml_kem_encap_op</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_crypto_asym.h&gt;</code></pre><h3>Data Fields</h3><p>rte_crypto_param message rte_crypto_param ek rte_crypto_param cipher rte_crypto_param sk</p><h2>Detailed Description</h2>
<p>PQC ML-KEM ENCAP op</p>

<p>Parameters for PQC ML-KEM encapsulation operation</p>
<p>Definition at line <b>861</b> of file <b>rte_crypto_asym.h</b>.</p> <h2>Field Documentation</h2> <h3><b>rte_crypto_param</b> message</h3>
<p>The message (of 32 bytes in length) for randomness.</p>
<p>Definition at line <b>862</b> of file <b>rte_crypto_asym.h</b>.</p> <h3><b>rte_crypto_param</b> ek</h3>
<p>The encapsulation key.</p>
<p>Definition at line <b>865</b> of file <b>rte_crypto_asym.h</b>.</p> <h3><b>rte_crypto_param</b> cipher</h3>
<p>Pointer to output data</p>
<ul> <li>The computed cipher.</li> <li>Refer rte_crypto_ml_kem_cipher_size for size of buffer.</li>
</ul>
<p>Definition at line <b>868</b> of file <b>rte_crypto_asym.h</b>.</p> <h3><b>rte_crypto_param</b> sk</h3>
<p>Pointer to output data</p>
<dl> 
<dt>•</dt> 
<dd>The computed shared secret key (32 bytes).</dd>
</dl>
<p>Definition at line <b>875</b> of file <b>rte_crypto_asym.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

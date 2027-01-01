---
title: "rte_cryptodev_asymmetric_xform_capability(3)"
name: "rte_cryptodev_asymmetric_xform_capability"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_cryptodev_asymmetric_xform_capability/"
description: "rte_cryptodev_asymmetric_xform_capability"
---

<p>rte_cryptodev_asymmetric_xform_capability</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_cryptodev.h&gt;</code></pre><h3>Data Fields</h3><p>enum rte_crypto_asym_xform_type xform_type uint32_t op_types uint64_t hash_algos</p><h2>Detailed Description</h2>
<p>Asymmetric Xform Crypto Capability</p>
<p>Definition at line <b>163</b> of file <b>rte_cryptodev.h</b>.</p> <h2>Field Documentation</h2> <h3>enum <b>rte_crypto_asym_xform_type</b> xform_type</h3>
<p>Transform type: RSA/MODEXP/DH/DSA/MODINV</p>
<p>Definition at line <b>164</b> of file <b>rte_cryptodev.h</b>.</p> <h3>uint32_t op_types</h3>
<p>Bitmask for supported <b>rte_crypto_asym_op_type</b> or <b>rte_crypto_ml_kem_op_type</b> or <b>rte_crypto_ml_dsa_op_type</b> or <b>rte_crypto_asym_ke_type</b>. Which enum is used is determined by the <b>rte_crypto_asym_xform_type</b>. For key exchange algorithms like Diffie-Hellman it is <b>rte_crypto_asym_ke_type</b>, for ML-KEM algorithms it is <b>rte_crypto_ml_kem_op_type</b>, for ML-DSA algorithms it is <b>rte_crypto_ml_dsa_op_type</b>, or others it is <b>rte_crypto_asym_op_type</b>.</p>
<p>Definition at line <b>167</b> of file <b>rte_cryptodev.h</b>.</p> <h3>struct <b>rte_crypto_param_range</b> modlen</h3>
<p>Range of modulus length supported by modulus based xform. Value 0 mean implementation default</p>
<p>Definition at line <b>181</b> of file <b>rte_cryptodev.h</b>.</p> <h3>uint8_t internal_rng</h3>
<p>Availability of random number generator for Elliptic curve based xform. Value 0 means unavailable, and application should pass the required random value. Otherwise, PMD would internally compute the random number.</p>
<p>Definition at line <b>186</b> of file <b>rte_cryptodev.h</b>.</p> <h3>uint32_t op_capa[RTE_CRYPTO_ASYM_OP_LIST_END]</h3>
<p>Operation specific capabilities.</p>
<p>Definition at line <b>192</b> of file <b>rte_cryptodev.h</b>.</p> <h3>uint32_t mlkem_capa[RTE_CRYPTO_ML_KEM_OP_END]</h3>
<p>Bitmask of supported ML-KEM parameter sets.</p>
<p>Definition at line <b>195</b> of file <b>rte_cryptodev.h</b>.</p> <h3>uint32_t mldsa_capa[RTE_CRYPTO_ML_DSA_OP_END]</h3>
<p>Bitmask of supported ML-DSA parameter sets.</p>
<p>Definition at line <b>198</b> of file <b>rte_cryptodev.h</b>.</p> <h3>uint64_t hash_algos</h3>
<p>Bitmask of hash algorithms supported for op_type.</p>
<p>Definition at line <b>202</b> of file <b>rte_cryptodev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

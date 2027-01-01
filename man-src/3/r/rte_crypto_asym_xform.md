---
title: "rte_crypto_asym_xform(3)"
name: "rte_crypto_asym_xform"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_crypto_asym_xform/"
description: "rte_crypto_asym_xform"
---

<p>rte_crypto_asym_xform</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_crypto_asym.h&gt;</code></pre><h3>Data Fields</h3><p>struct rte_crypto_asym_xform * next enum rte_crypto_asym_xform_type xform_type</p><h2>Detailed Description</h2>
<p>Asymmetric crypto transform data</p>

<p>Structure describing asym xforms.</p>
<p>Definition at line <b>1056</b> of file <b>rte_crypto_asym.h</b>.</p> <h2>Field Documentation</h2> <h3>struct <b>rte_crypto_asym_xform</b>* next</h3>
<p>Pointer to next xform to set up xform chain.</p>
<p>Definition at line <b>1057</b> of file <b>rte_crypto_asym.h</b>.</p> <h3>enum <b>rte_crypto_asym_xform_type</b> xform_type</h3>
<p>Asymmetric crypto transform</p>
<p>Definition at line <b>1059</b> of file <b>rte_crypto_asym.h</b>.</p> <h3>struct <b>rte_crypto_rsa_xform</b> rsa</h3>
<p>RSA xform parameters</p>
<p>Definition at line <b>1063</b> of file <b>rte_crypto_asym.h</b>.</p> <h3>struct <b>rte_crypto_modex_xform</b> modex</h3>
<p>Modular Exponentiation xform parameters</p>
<p>Definition at line <b>1066</b> of file <b>rte_crypto_asym.h</b>.</p> <h3>struct <b>rte_crypto_modinv_xform</b> modinv</h3>
<p>Modular Multiplicative Inverse xform parameters</p>
<p>Definition at line <b>1069</b> of file <b>rte_crypto_asym.h</b>.</p> <h3>struct <b>rte_crypto_dh_xform</b> dh</h3>
<p>DH xform parameters</p>
<p>Definition at line <b>1072</b> of file <b>rte_crypto_asym.h</b>.</p> <h3>struct <b>rte_crypto_dsa_xform</b> dsa</h3>
<p>DSA xform parameters</p>
<p>Definition at line <b>1075</b> of file <b>rte_crypto_asym.h</b>.</p> <h3>struct <b>rte_crypto_ec_xform</b> ec</h3>
<p>EC xform parameters, used by elliptic curve based operations.</p>
<p>Definition at line <b>1078</b> of file <b>rte_crypto_asym.h</b>.</p> <h3>struct <b>rte_crypto_ml_kem_xform</b> mlkem</h3>
<p>PQC ML-KEM xform parameters</p>
<p>Definition at line <b>1083</b> of file <b>rte_crypto_asym.h</b>.</p> <h3>struct <b>rte_crypto_ml_dsa_xform</b> mldsa</h3>
<p>PQC ML-DSA xform parameters</p>
<p>Definition at line <b>1086</b> of file <b>rte_crypto_asym.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

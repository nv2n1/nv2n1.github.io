---
title: "rte_crypto_ml_dsa_xform(3)"
name: "rte_crypto_ml_dsa_xform"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_crypto_ml_dsa_xform/"
description: "rte_crypto_ml_dsa_xform"
---

<p>rte_crypto_ml_dsa_xform</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_crypto_asym.h&gt;</code></pre><h3>Data Fields</h3><p>enum rte_crypto_ml_dsa_type type bool sign_deterministic bool sign_prehash</p><h2>Detailed Description</h2>
<p>PQC ML-DSA transform data</p>

<p>Structure describing ML-DSA xform parameters</p>
<p>Definition at line <b>945</b> of file <b>rte_crypto_asym.h</b>.</p> <h2>Field Documentation</h2> <h3>enum <b>rte_crypto_ml_dsa_type</b> type</h3>
<p>ML-DSA xform type</p>
<p>Definition at line <b>946</b> of file <b>rte_crypto_asym.h</b>.</p> <h3>bool sign_deterministic</h3>
<p>The signature generated using deterministic method.</p>
<p>Definition at line <b>949</b> of file <b>rte_crypto_asym.h</b>.</p> <h3>bool sign_prehash</h3>
<p>The signature generated using prehash or pure routine.</p>
<p>Definition at line <b>952</b> of file <b>rte_crypto_asym.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

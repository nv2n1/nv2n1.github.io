---
title: "rte_pmd_cnxk_crypto_ae_ec_group_params(3)"
name: "rte_pmd_cnxk_crypto_ae_ec_group_params"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_pmd_cnxk_crypto_ae_ec_group_params/"
description: "rte_pmd_cnxk_crypto_ae_ec_group_params – AE EC (Elliptic Curve) group parameters structure."
---

<p>rte_pmd_cnxk_crypto_ae_ec_group_params – AE EC (Elliptic Curve) group parameters structure.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_pmd_cnxk_crypto.h&gt;</code></pre><h2>Detailed Description</h2>
<p>AE EC (Elliptic Curve) group parameters structure.</p>
<p>This structure holds the parameters for an elliptic curve group used in AE (Asymmetric Encryption) operations. It contains the prime, order, and curve constants (consta and constb), each represented as a byte array with an associated length. The maximum length is set to accommodate the largest supported curve (e.g., P521).</p>
<p>Definition at line <b>106</b> of file <b>rte_pmd_cnxk_crypto.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

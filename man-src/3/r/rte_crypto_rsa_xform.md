---
title: "rte_crypto_rsa_xform(3)"
name: "rte_crypto_rsa_xform"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_crypto_rsa_xform/"
description: "rte_crypto_rsa_xform"
---

<p>rte_crypto_rsa_xform</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_crypto_asym.h&gt;</code></pre><h3>Data Fields</h3><p>rte_crypto_uint n rte_crypto_uint e struct rte_crypto_rsa_padding padding</p><h2>Detailed Description</h2>
<p>Asymmetric RSA transform data</p>

<p>Structure describing RSA xform params</p>
<p>Definition at line <b>345</b> of file <b>rte_crypto_asym.h</b>.</p> <h2>Field Documentation</h2> <h3><b>rte_crypto_uint</b> n</h3>
<p>the RSA modulus</p>
<p>Definition at line <b>346</b> of file <b>rte_crypto_asym.h</b>.</p> <h3><b>rte_crypto_uint</b> e</h3>
<p>the RSA public exponent</p>
<p>Definition at line <b>348</b> of file <b>rte_crypto_asym.h</b>.</p> <h3><b>rte_crypto_uint</b> d</h3>
<p>the RSA private exponent</p>
<p>Definition at line <b>354</b> of file <b>rte_crypto_asym.h</b>.</p> <h3>struct <b>rte_crypto_rsa_priv_key_qt</b> qt</h3>
<p>qt - Private key in quintuple format</p>
<p>Definition at line <b>356</b> of file <b>rte_crypto_asym.h</b>.</p> <h3>struct <b>rte_crypto_rsa_padding</b> padding</h3>
<p>RSA padding information</p>
<p>Definition at line <b>360</b> of file <b>rte_crypto_asym.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

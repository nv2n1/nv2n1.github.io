---
title: "rte_crypto_dsa_xform(3)"
name: "rte_crypto_dsa_xform"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_crypto_dsa_xform/"
description: "rte_crypto_dsa_xform"
---

<p>rte_crypto_dsa_xform</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_crypto_asym.h&gt;</code></pre><h3>Data Fields</h3><p>rte_crypto_uint p rte_crypto_uint q rte_crypto_uint g rte_crypto_uint x</p><h2>Detailed Description</h2>
<p>Asymmetric Digital Signature transform operation</p>

<p>Structure describing DSA xform params</p>
<p>Definition at line <b>403</b> of file <b>rte_crypto_asym.h</b>.</p> <h2>Field Documentation</h2> <h3><b>rte_crypto_uint</b> p</h3>
<p>Prime modulus</p>
<p>Definition at line <b>404</b> of file <b>rte_crypto_asym.h</b>.</p> <h3><b>rte_crypto_uint</b> q</h3>
<p>Order of the subgroup</p>
<p>Definition at line <b>406</b> of file <b>rte_crypto_asym.h</b>.</p> <h3><b>rte_crypto_uint</b> g</h3>
<p>Generator of the subgroup</p>
<p>Definition at line <b>408</b> of file <b>rte_crypto_asym.h</b>.</p> <h3><b>rte_crypto_uint</b> x</h3>
<p>x: Private key of the signer</p>
<p>Definition at line <b>410</b> of file <b>rte_crypto_asym.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

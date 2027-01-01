---
title: "rte_crypto_ec_xform(3)"
name: "rte_crypto_ec_xform"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_crypto_ec_xform/"
description: "rte_crypto_ec_xform"
---

<p>rte_crypto_ec_xform</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_crypto_asym.h&gt;</code></pre><h3>Data Fields</h3><p>enum rte_crypto_curve_id curve_id rte_crypto_uint pkey struct rte_crypto_ec_point q</p><h2>Detailed Description</h2>
<p>Asymmetric elliptic curve transform data</p>

<p>Structure describing all EC based xform params</p>
<p>Definition at line <b>419</b> of file <b>rte_crypto_asym.h</b>.</p> <h2>Field Documentation</h2> <h3>enum <b>rte_crypto_curve_id</b> curve_id</h3>
<p>Pre-defined ec groups</p>
<p>Definition at line <b>420</b> of file <b>rte_crypto_asym.h</b>.</p> <h3><b>rte_crypto_uint</b> pkey</h3>
<p>Private key</p>
<p>Definition at line <b>423</b> of file <b>rte_crypto_asym.h</b>.</p> <h3>struct <b>rte_crypto_ec_point</b> q</h3>
<p>Public key</p>
<p>Definition at line <b>426</b> of file <b>rte_crypto_asym.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

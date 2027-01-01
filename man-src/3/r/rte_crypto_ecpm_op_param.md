---
title: "rte_crypto_ecpm_op_param(3)"
name: "rte_crypto_ecpm_op_param"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_crypto_ecpm_op_param/"
description: "rte_crypto_ecpm_op_param"
---

<p>rte_crypto_ecpm_op_param</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_crypto_asym.h&gt;</code></pre><h3>Data Fields</h3><p>struct rte_crypto_ec_point p struct rte_crypto_ec_point r rte_crypto_param scalar</p><h2>Detailed Description</h2>
<p>Structure for EC point multiplication operation param</p>
<p>Definition at line <b>660</b> of file <b>rte_crypto_asym.h</b>.</p> <h2>Field Documentation</h2> <h3>struct <b>rte_crypto_ec_point</b> p</h3>
<p>x and y coordinates of input point</p>
<p>Definition at line <b>661</b> of file <b>rte_crypto_asym.h</b>.</p> <h3>struct <b>rte_crypto_ec_point</b> r</h3>
<p>x and y coordinates of resultant point</p>
<p>Definition at line <b>664</b> of file <b>rte_crypto_asym.h</b>.</p> <h3><b>rte_crypto_param</b> scalar</h3>
<p>Scalar to multiply the input point</p>
<p>Definition at line <b>667</b> of file <b>rte_crypto_asym.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

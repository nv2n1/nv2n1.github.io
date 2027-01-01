---
title: "rte_crypto_param_range(3)"
name: "rte_crypto_param_range"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_crypto_param_range/"
description: "rte_crypto_param_range"
---

<p>rte_crypto_param_range</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_cryptodev.h&gt;</code></pre><h3>Data Fields</h3><p>uint16_t min uint16_t max uint16_t increment</p><h2>Detailed Description</h2>
<p>Crypto parameters range description</p>
<p>Definition at line <b>84</b> of file <b>rte_cryptodev.h</b>.</p> <h2>Field Documentation</h2> <h3>uint16_t min</h3>
<p>minimum size</p>
<p>Definition at line <b>85</b> of file <b>rte_cryptodev.h</b>.</p> <h3>uint16_t max</h3>
<p>maximum size</p>
<p>Definition at line <b>86</b> of file <b>rte_cryptodev.h</b>.</p> <h3>uint16_t increment</h3>
<p>if a range of sizes are supported, this parameter is used to indicate increments in byte size that are supported between the minimum and maximum</p>
<p>Definition at line <b>87</b> of file <b>rte_cryptodev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

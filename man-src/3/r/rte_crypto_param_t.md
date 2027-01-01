---
title: "rte_crypto_param_t(3)"
name: "rte_crypto_param_t"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_crypto_param_t/"
description: "rte_crypto_param_t"
---

<p>rte_crypto_param_t</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_crypto_asym.h&gt;</code></pre><h3>Data Fields</h3><p>uint8_t * data rte_iova_t iova size_t length</p><h2>Detailed Description</h2>
<p>Buffer to hold crypto params required for asym operations.</p>

<p>These buffers can be used for both input to PMD and output from PMD. When used for output from PMD, application has to ensure the buffer is large enough to hold the target data.</p>

<p>If an operation requires the PMD to generate a random number, and the device supports CSRNG, 'data' should be set to NULL. The crypto parameter in question will not be used by the PMD, as it is internally generated.</p>
<p>Definition at line <b>245</b> of file <b>rte_crypto_asym.h</b>.</p> <h2>Field Documentation</h2> <h3>uint8_t* data</h3>
<p>pointer to buffer holding data</p>
<p>Definition at line <b>246</b> of file <b>rte_crypto_asym.h</b>.</p> <h3><b>rte_iova_t</b> iova</h3>
<p>IO address of data buffer</p>
<p>Definition at line <b>248</b> of file <b>rte_crypto_asym.h</b>.</p> <h3>size_t length</h3>
<p>length of data in bytes</p>
<p>Definition at line <b>250</b> of file <b>rte_crypto_asym.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

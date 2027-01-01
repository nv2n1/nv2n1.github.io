---
title: "rte_comp_compress_xform(3)"
name: "rte_comp_compress_xform"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_comp_compress_xform/"
description: "rte_comp_compress_xform"
---

<p>rte_comp_compress_xform</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_comp.h&gt;</code></pre><h3>Data Fields</h3><p>enum rte_comp_algorithm algo union { struct rte_comp_deflate_params deflate struct rte_comp_lz4_params lz4 }; int level uint8_t window_size enum rte_comp_checksum_type chksum enum rte_comp_hash_algorithm hash_algo</p><h2>Detailed Description</h2>
<p>Setup Data for compression</p>
<p>Definition at line <b>306</b> of file <b>rte_comp.h</b>.</p> <h2>Field Documentation</h2> <h3>enum <b>rte_comp_algorithm</b> algo</h3>
<p>Algorithm to use for compress operation</p>
<p>Definition at line <b>307</b> of file <b>rte_comp.h</b>.</p> <h3>struct <b>rte_comp_deflate_params</b> deflate</h3>
<p>Parameters specific to the deflate algorithm</p>
<p>Definition at line <b>310</b> of file <b>rte_comp.h</b>.</p> <h3>struct <b>rte_comp_lz4_params</b> lz4</h3>
<p>Parameters specific to the LZ4 algorithm</p>
<p>Definition at line <b>312</b> of file <b>rte_comp.h</b>.</p> <h3>union { ... }</h3>
<p>Algorithm specific parameters</p> <h3>int level</h3>
<p>Compression level</p>
<p>Definition at line <b>315</b> of file <b>rte_comp.h</b>.</p> <h3>uint8_t window_size</h3>
<p>Base two log value of sliding window to be used. If window size can't be supported by the PMD then it may fall back to a smaller size. This is likely to result in a worse compression ratio.</p>
<p>Definition at line <b>317</b> of file <b>rte_comp.h</b>.</p> <h3>enum <b>rte_comp_checksum_type</b> chksum</h3>
<p>Type of checksum to generate on the uncompressed data</p>
<p>Definition at line <b>322</b> of file <b>rte_comp.h</b>.</p> <h3>enum <b>rte_comp_hash_algorithm</b> hash_algo</h3>
<p>Hash algorithm to be used with compress operation. Hash is always done on plaintext.</p>
<p>Definition at line <b>324</b> of file <b>rte_comp.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

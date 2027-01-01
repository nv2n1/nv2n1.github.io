---
title: "rte_comp_decompress_xform(3)"
name: "rte_comp_decompress_xform"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_comp_decompress_xform/"
description: "rte_comp_decompress_xform"
---

<p>rte_comp_decompress_xform</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_comp.h&gt;</code></pre><h3>Data Fields</h3><p>enum rte_comp_algorithm algo enum rte_comp_checksum_type chksum uint8_t window_size union { struct rte_comp_inflate_params inflate struct rte_comp_lz4_params lz4 }; enum rte_comp_hash_algorithm hash_algo</p><h2>Detailed Description</h2>
<p>Setup Data for decompression.</p>
<p>Definition at line <b>333</b> of file <b>rte_comp.h</b>.</p> <h2>Field Documentation</h2> <h3>enum <b>rte_comp_algorithm</b> algo</h3>
<p>Algorithm to use for decompression</p>
<p>Definition at line <b>334</b> of file <b>rte_comp.h</b>.</p> <h3>enum <b>rte_comp_checksum_type</b> chksum</h3>
<p>Type of checksum to generate on the decompressed data</p>
<p>Definition at line <b>336</b> of file <b>rte_comp.h</b>.</p> <h3>uint8_t window_size</h3>
<p>Base two log value of sliding window which was used to generate compressed data. If window size can't be supported by the PMD then setup of stream or private_xform should fail.</p>
<p>Definition at line <b>338</b> of file <b>rte_comp.h</b>.</p> <h3>struct <b>rte_comp_inflate_params</b> inflate</h3>
<p>Parameters specific to the deflate algorithm</p>
<p>Definition at line <b>344</b> of file <b>rte_comp.h</b>.</p> <h3>struct <b>rte_comp_lz4_params</b> lz4</h3>
<p>Parameters specific to the LZ4 algorithm</p>
<p>Definition at line <b>346</b> of file <b>rte_comp.h</b>.</p> <h3>union { ... }</h3>
<p>Algorithm specific parameters</p> <h3>enum <b>rte_comp_hash_algorithm</b> hash_algo</h3>
<p>Hash algorithm to be used with decompress operation. Hash is always done on plaintext.</p>
<p>Definition at line <b>349</b> of file <b>rte_comp.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

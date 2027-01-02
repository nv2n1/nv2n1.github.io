---
title: "srf_index_hash(1)"
name: "srf_index_hash"
section: "1"
letter: "s"
url: "/docs/linux/man/1-srf_index_hash/"
description: "srf_index_hash – Adds a hash-table index to an SRF file."
---

<p><b>srf_index_hash</b> - Adds a hash-table index to an SRF file.</p>
 <h2>SYNOPSIS</h2>
<pre><code>srf_index_hash [-c] srf_archive</code></pre><h2>DESCRIPTION</h2>
<p><b>srf_index_hash</b> adds and index to an SRF file or replaces an existing index with a new one. In the case of concatenated SRF files only the index at the end of a file will be replaced, but internal indices will not be consulted by SRF tools.</p>
<p>The index is a hash table indexing the sequence names only. The name itself does not appear in the index, rather the top 7-bits of a 64-bit hash key are held in the index along with N-bits used to determine the hash bucket. This reduces the index size to around 10-15 bytes per sequence.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b></dt> 
<dd>Check only. This requests that the index is not produced, but the checks performed during the creation of an index (such as looking for duplicate sequence names) are still performed.  </dd>
</dl> <h2>AUTHOR</h2>
<p>James Bonfield, Wellcome Trust Sanger Institute</p>

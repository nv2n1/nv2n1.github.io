---
title: "cbfs-compression-tool(8)"
name: "cbfs-compression-tool"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cbfs-compression-tool/"
description: "cbfs-compression-tool – Benchmark compression tool (coreboot tools)"
---

<p>cbfs-compression-tool – Benchmark compression tool (coreboot tools)</p> <h2>SYNOPSIS</h2>
<pre><code>cbfs-compression-tool benchmark
cbfs-compression-tool compress &lt;infile&gt; &lt;outfile&gt; &lt;algo&gt;
cbfs-compression-tool rawcompress &lt;infile&gt; &lt;outfile&gt; &lt;algo&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Benchmark compression algorithms or compress input file into output with a given algorithm</p>
<p><i>cbfs-compression-tool benchmark</i></p>
<p>runs benchmarks for all implemented algorithms</p>
<p><i>cbfs-compression-tool compress inFile outFile algo</i></p>
<p>compresses inFile with algo and stores in outFile</p>
<pre>compress file format:
4 bytes little endian: algorithm ID (as used in CBFS)
4 bytes little endian: uncompressed size
...: compressed data stream</pre> <pre><i>cbfs-compression-tool rawcompress inFile outFile algo</i></pre> <pre>compresses inFile with algo and stores in outFile without header

compress file format:
...: compressed data stream</pre> <h2>AUTHORS</h2>
<pre>coresystems GmbH.
Man page written by Ahmad Khalifa.</pre>

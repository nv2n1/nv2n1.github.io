---
title: "mtbl_info(1)"
name: "mtbl_info"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mtbl_info/"
description: "mtbl_info – display information about an MTBL file"
---

<p>mtbl_info – display information about an MTBL file</p> <h2>SYNOPSIS</h2>
<pre><code>mtbl_info FILE [FILE]...</code></pre><h2>DESCRIPTION</h2>
<p><b>mtbl_info</b>(1) displays the following information about the MTBL files specified on the command line.</p>
<p><i>file name</i> — the name of the MTBL file.</p>
<p><i>file size</i> — the total size of the MTBL file, in bytes.</p>
<p><i>index bytes</i> — the total number of bytes and proportion of the total file size consumed by the index.</p>
<p><i>data block bytes</i> — the total number of bytes and proportion of the total file size consumed by data blocks.</p>
<p><i>data block size</i> — the maximum size of an uncompressed data block.</p>
<p><i>data block count</i> — the total number of data blocks.</p>
<p><i>entry count</i> — the total number of key-value entries.</p>
<p><i>key bytes</i> — the total number of bytes that all keys in the file would occupy if stored end-to-end in a byte array with no delimiters.</p>
<p><i>value bytes</i> — the total number of bytes that all values in the file would occupy if stored end-to-end in a byte array with no delimiters.</p>
<p><i>compression algorithm</i> — the algorithm used to compress data blocks. Possible values are &quot;none&quot;, &quot;snappy&quot;, &quot;zlib&quot;, &quot;lz4&quot;, &quot;lz4hc&quot;, and &quot;zstd&quot;.</p>
<p><i>compactness</i> — a rough metric comparing the total number of bytes in the key-value entries with the total size of the MTBL file. It is calculated as (file size) / (key bytes + value bytes), and thus takes into account the gains of data block compression and prefix key compression against the overhead of the index, metadata, and data block offset arrays.</p>

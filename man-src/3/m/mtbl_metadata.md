---
title: "mtbl_metadata(3)"
name: "mtbl_metadata"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtbl_metadata/"
description: "mtbl_metadata – get MTBL file metadata"
---

<p>mtbl_metadata – get MTBL file metadata</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;mtbl.h&gt;
mtbl_file_version
mtbl_metadata_file_version(const struct mtbl_metadata *m);
uint64_t
mtbl_metadata_index_block_offset(const struct mtbl_metadata *m);
uint64_t
mtbl_metadata_data_block_size(const struct mtbl_metadata *m);
mtbl_compression_type
mtbl_metadata_compression_algorithm(const struct mtbl_metadata *m);
uint64_t
mtbl_metadata_count_entries(const struct mtbl_metadata *m);
uint64_t
mtbl_metadata_count_data_blocks(const struct mtbl_metadata *m);
uint64_t
mtbl_metadata_bytes_data_blocks(const struct mtbl_metadata *m);
uint64_t
mtbl_metadata_bytes_index_block(const struct mtbl_metadata *m);
uint64_t
mtbl_metadata_bytes_keys(const struct mtbl_metadata *m);
uint64_t
mtbl_metadata_bytes_values(const struct mtbl_metadata *m);</code></pre><h2>DESCRIPTION</h2>
<p>An <b>mtbl_metadata</b> object may be obtained from an <b>mtbl_reader</b>(3). Its accessors export attributes and file statistics that are recorded in the metadata block.</p> <h2>RETURN VALUE</h2> <h3>mtbl_metadata_file_version()</h3>
<p>File format version of the MTBL file. Either MTBL_FORMAT_V1 or MTBL_FORMAT_V2.</p> <h3>mtbl_metadata_index_block_offset()</h3>
<p>Byte offset in the MTBL file where the index begins.</p> <h3>mtbl_metadata_data_block_size()</h3>
<p>Maximum size of an uncompressed data block, see <b>mtbl_writer</b>(3).</p> <h3>mtbl_metadata_compression_algorithm()</h3>
<p>One of the <b>compression</b> values allowed by <b>mtbl_writer</b>(3).</p> <h3>mtbl_metadata_count_entries()</h3>
<p>Total number of key-value entries.</p> <h3>mtbl_metadata_count_data_blocks()</h3>
<p>Total number of data blocks.</p> <h3>mtbl_metadata_bytes_data_blocks()</h3>
<p>Total number of bytes consumed by data blocks.</p> <h3>mtbl_metadata_bytes_index_block()</h3>
<p>Total number of bytes consumed by the index.</p> <h3>mtbl_metadata_bytes_keys()</h3>
<p>Total number of bytes that all keys would occupy if stored end-to-end in a byte array with no delimiters.</p> <h3>mtbl_metadata_bytes_values()</h3>
<p>Total number of bytes that all values in the file would occupy if stored end-to-end in a byte array with no delimiters.</p>

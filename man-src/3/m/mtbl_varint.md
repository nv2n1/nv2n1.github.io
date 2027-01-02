---
title: "mtbl_varint(3)"
name: "mtbl_varint"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtbl_varint/"
description: "mtbl_varint – Variable-width encoding and decoding of 32 and 64 bit integers"
---

<p>mtbl_varint – Variable-width encoding and decoding of 32 and 64 bit integers</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;mtbl.h&gt;
unsigned mtbl_varint_length(uint64_t value);
unsigned mtbl_varint_length_packed(const uint8_t *buf, size_t len_buf);
size_t mtbl_varint_encode32(uint8_t *ptr, uint32_t value);
size_t mtbl_varint_encode64(uint8_t *ptr, uint64_t value);
size_t mtbl_varint_decode32(const uint8_t *ptr, uint32_t *value);
size_t mtbl_varint_decode64(const uint8_t *ptr, uint64_t *value);</code></pre><h2>DESCRIPTION</h2>
<p><b>mtbl_varint_encode32</b>() and <b>mtbl_varint_encode64</b>() write the 32 or 64 bit quantity, respectively, in the argument <i>value</i> to the buffer in the argument <i>dst</i>. The quantity will be written in using a variable-width encoding that uses at most 5 bytes for a 32 bit quantity or 10 bytes for a 64 bit quantity.</p>
<p><b>mtbl_varint_decode32</b>() and <b>mtbl_varint_decode64</b>() read the 32 or 64 bit varint quantity, respectively, in the argument <i>ptr</i>. The quantity read will be placed in the argument <i>value</i>.</p>
<p>Bounds checking must be performed by the caller.</p> <h2>RETURN VALUE</h2>
<p><b>mtbl_varint_encode32</b>() and <b>mtbl_varint_encode64</b>() return the number of bytes written to <i>dst</i>.</p>
<p><b>mtbl_varint_decode32</b>() and <b>mtbl_varint_decode64</b>() return the number of bytes read from <i>ptr</i>.</p>
<p><b>mtbl_varint_length</b>() returns the number of bytes that its argument <i>value</i> would require in the variable-width encoding.</p>
<p><b>mtbl_varint_length_packed</b>() returns the number of bytes consumed by the variable-width encoded quantity at its argument <i>data</i>. It will read at most <i>len_buf</i> bytes from <i>data</i>. The value 0 is returned if a valid varint is not present.</p>

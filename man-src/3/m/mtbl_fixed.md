---
title: "mtbl_fixed(3)"
name: "mtbl_fixed"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtbl_fixed/"
description: "mtbl_fixed – Fixed-width encoding and decoding of 32 and 64 bit integers"
---

<p>mtbl_fixed – Fixed-width encoding and decoding of 32 and 64 bit integers</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;mtbl.h&gt;
size_t mtbl_fixed_encode32(uint8_t *dst, uint32_t value);
size_t mtbl_fixed_encode64(uint8_t *dst, uint64_t value);
uint32_t mtbl_fixed_decode32(const uint8_t *ptr);
uint64_t mtbl_fixed_decode64(const uint8_t *ptr);</code></pre><h2>DESCRIPTION</h2>
<p><b>mtbl_fixed_encode32</b>() and <b>mtbl_fixed_encode64</b>() write the 32 or 64 bit quantity, respectively, in the argument <i>value</i> to the buffer in the argument <i>dst</i>. The quantity will be written in little endian order, regardless of host architecture.</p>
<p><b>mtbl_fixed_decode32</b>() and <b>mtbl_fixed_decode64</b>() read and return the 32 or 64 bit quantity, respectively, in the argument <i>ptr</i>. The quantity will be read in little endian order, regardless of host architecture.</p>
<p>Bounds checking must be performed by the caller.</p> <h2>RETURN VALUE</h2>
<p><b>mtbl_fixed_encode32</b>() and <b>mtbl_fixed_encode64</b>() return the number of bytes written to the buffer. (4 or 8, respectively.)</p>
<p><b>mtbl_fixed_decode32</b>() and <b>mtbl_fixed_decode64</b>() return the decoded quantity.</p>

---
title: "mtbl_crc32c(3)"
name: "mtbl_crc32c"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtbl_crc32c/"
description: "mtbl_crc32c – calculate CRC32C checksum"
---

<p>mtbl_crc32c – calculate CRC32C checksum</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;mtbl.h&gt;
uint32_t mtbl_crc32c(const uint8_t *buffer, size_t length);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>mtbl_crc32c</b>() function calculates the CRC32C checksum of a sequence of bytes of length <i>length</i>. The <i>buffer</i> argument points to the start of the sequence.</p> <h2>RETURN VALUE</h2>
<p>The CRC32C checksum.</p>

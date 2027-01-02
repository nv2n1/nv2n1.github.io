---
title: "gensio_bswap(3)"
name: "gensio_bswap"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gensio_bswap/"
description: "gensio_bswap – Byte swapping routines."
---

<p>gensio_bswap_16, gensio_bswap_32, gensio_bswap_64, GENSIO_IS_BIG_ENDIAN, GENSIO_IS_LITTLE_ENDIAN, gensio_bswap_16_from_be, gensio_bswap_32_from_be, gensio_bswap_64_from_be, gensio_bswap_16_to_be, gensio_bswap_32_to_be, gensio_bswap_64_to_be, gensio_bswap_16_from_le, gensio_bswap_32_from_le, gensio_bswap_64_from_le, gensio_bswap_16_to_le, gensio_bswap_32_to_le, gensio_bswap_64_to_le - Byte swapping routines.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gensio/gensio_byteswap.h&gt;</code></pre><dl> 
<dt><b>uint[16|32|64]_t gensio_bswap_[16|32|64](v)</b></dt> 
 
<dt><b>uint[16|32|64]_t gensio_bswap_[16|32|64]_[from|to]_[be|le](v)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p>These routine perform normal byte swapping operations in 16, 32, and 64-bit values. The <b>gensio_bswap_[16|32|64]()</b> perform an unconditional byte swap. The <b>gensio_bswap_[16|32|64]_[from|to]_[be|le]</b> will byte swap from/to the given endianness depending on the host platforms endianness.</p>
<p><b>GENSIO_IS_BIG_ENDIAN</b> and <b>GENSIO_IS_LITTLE_ENDIAN</b> will be true or false depending on the host endian's endianness.</p> <h2>RETURN VALUES</h2>
<p>The integer, byte swapped, will be returned.</p> <h2>SEE ALSO</h2>
<p>gensio(5)</p>

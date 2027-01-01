---
title: "ec_murmurhash3(3)"
name: "ec_murmurhash3"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_murmurhash3/"
description: "ec_murmurhash3 – Calculate a 32-bit murmurhash3."
---

<p>ec_murmurhash3 – Calculate a 32-bit murmurhash3.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/murmurhash.h&gt;
uint32_t ec_murmurhash3(
    /*
     * The key (the unaligned variable-length array of bytes).
     */
    const void   *key,
    int           len,   /* The length of the key, counting by bytes. */
    uint32_t      seed   /* Can be any 4-byte value initialization value. */
);</code></pre><h2>RETURN VALUE</h2>
<p>A 32-bit hash.</p> <h2>SEE ALSO</h2>
<p><i>ec_murmurhash_rotl32</i>(3), <i>ec_murmurhash3_fmix32</i>(3), <i>ec_murmurhash3_mix32</i>(3), <i>ec_murmurhash3_add32</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>

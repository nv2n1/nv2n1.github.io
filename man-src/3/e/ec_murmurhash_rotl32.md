---
title: "ec_murmurhash_rotl32(3)"
name: "ec_murmurhash_rotl32"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_murmurhash_rotl32/"
description: "ec_murmurhash_rotl32 – Hash rotation."
---

<p>ec_murmurhash_rotl32 – Hash rotation.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/murmurhash.h&gt;
static uint32_t ec_murmurhash_rotl32(
    uint32_t  x,
    int8_t    r
);</code></pre><h2>SEE ALSO</h2>
<p><i>ec_murmurhash3</i>(3), <i>ec_murmurhash3_fmix32</i>(3), <i>ec_murmurhash3_mix32</i>(3), <i>ec_murmurhash3_add32</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>

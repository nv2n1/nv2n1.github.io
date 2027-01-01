---
title: "ec_murmurhash3_fmix32(3)"
name: "ec_murmurhash3_fmix32"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_murmurhash3_fmix32/"
description: "ec_murmurhash3_fmix32 – Final mix: force all bits of a hash block to avalanche."
---

<p>ec_murmurhash3_fmix32 – Final mix: force all bits of a hash block to avalanche.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/murmurhash.h&gt;
static uint32_t ec_murmurhash3_fmix32(
    uint32_t  h
);</code></pre><h2>SEE ALSO</h2>
<p><i>ec_murmurhash3</i>(3), <i>ec_murmurhash_rotl32</i>(3), <i>ec_murmurhash3_mix32</i>(3), <i>ec_murmurhash3_add32</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>

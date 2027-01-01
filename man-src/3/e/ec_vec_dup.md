---
title: "ec_vec_dup(3)"
name: "ec_vec_dup"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_vec_dup/"
description: "ec_vec_dup – Duplicate a vector."
---

<p>ec_vec_dup – Duplicate a vector.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/vec.h&gt;
struct ec_vec * ec_vec_dup(
    const struct ec_vec   *vec
);</code></pre><h2>SEE ALSO</h2>
<p><i>ec_vec_add_ptr</i>(3), <i>ec_vec_free</i>(3), <i>ec_vec</i>(3), <i>ec_vec_add_u8</i>(3), <i>ec_vec_add_u16</i>(3), <i>ec_vec_add_by_ref</i>(3), <i>ec_vec_get</i>(3), <i>ec_vec_ndup</i>(3), <i>ec_vec_add_u64</i>(3), <i>ec_vec_add_u32</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>

---
title: "ec_vec_ndup(3)"
name: "ec_vec_ndup"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_vec_ndup/"
description: "ec_vec_ndup – Duplicate a portion of a vector."
---

<p>ec_vec_ndup – Duplicate a portion of a vector.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/vec.h&gt;
struct ec_vec * ec_vec_ndup(
    const struct ec_vec   *vec,
    size_t                 off,
    size_t                 len
);</code></pre><h2>SEE ALSO</h2>
<p><i>ec_vec_add_ptr</i>(3), <i>ec_vec_free</i>(3), <i>ec_vec</i>(3), <i>ec_vec_add_u8</i>(3), <i>ec_vec_add_u16</i>(3), <i>ec_vec_add_by_ref</i>(3), <i>ec_vec_get</i>(3), <i>ec_vec_dup</i>(3), <i>ec_vec_add_u64</i>(3), <i>ec_vec_add_u32</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>

---
title: "ec_vec_add_ptr(3)"
name: "ec_vec_add_ptr"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_vec_add_ptr/"
description: "ec_vec_add_ptr – Add opaque element to a vector."
---

<p>ec_vec_add_ptr – Add opaque element to a vector.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/vec.h&gt;
int ec_vec_add_ptr(
    struct ec_vec   *vec,
    void            *elt
);</code></pre><h2>SEE ALSO</h2>
<p><i>ec_vec_free</i>(3), <i>ec_vec</i>(3), <i>ec_vec_add_u8</i>(3), <i>ec_vec_add_u16</i>(3), <i>ec_vec_add_by_ref</i>(3), <i>ec_vec_get</i>(3), <i>ec_vec_ndup</i>(3), <i>ec_vec_dup</i>(3), <i>ec_vec_add_u64</i>(3), <i>ec_vec_add_u32</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>

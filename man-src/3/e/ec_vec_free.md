---
title: "ec_vec_free(3)"
name: "ec_vec_free"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_vec_free/"
description: "ec_vec_free – Free a vector and all its contents."
---

<p>ec_vec_free – Free a vector and all its contents.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/vec.h&gt;
void ec_vec_free(
    struct ec_vec   *vec
);</code></pre><h2>SEE ALSO</h2>
<p><i>ec_vec_add_ptr</i>(3), <i>ec_vec</i>(3), <i>ec_vec_add_u8</i>(3), <i>ec_vec_add_u16</i>(3), <i>ec_vec_add_by_ref</i>(3), <i>ec_vec_get</i>(3), <i>ec_vec_ndup</i>(3), <i>ec_vec_dup</i>(3), <i>ec_vec_add_u64</i>(3), <i>ec_vec_add_u32</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>

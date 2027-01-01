---
title: "ec_strvec_len(3)"
name: "ec_strvec_len"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_strvec_len/"
description: "ec_strvec_len – Get the length of a string vector."
---

<p>ec_strvec_len – Get the length of a string vector.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/strvec.h&gt;
size_t ec_strvec_len(
    const struct ec_strvec   *strvec   /* The pointer to the string vector. */
);</code></pre><h2>RETURN VALUE</h2>
<p>The length of the vector.</p> <h2>SEE ALSO</h2>
<p><i>ec_strvec_set_attrs</i>(3), <i>ec_strvec_del_last</i>(3), <i>ec_strvec_val</i>(3), <i>ec_strvec_cmp</i>(3), <i>ec_strvec_sort</i>(3), <i>ec_strvec_from_array</i>(3), <i>ec_strvec_get_attrs</i>(3), <i>ec_strvec_dup</i>(3), <i>ec_strvec_set</i>(3), <i>ec_strvec_dump</i>(3), <i>ec_strvec_sh_lex_str</i>(3), <i>ec_strvec_add</i>(3), <i>ec_strvec_free</i>(3), <i>ec_strvec</i>(3), <i>ec_strvec_ndup</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>

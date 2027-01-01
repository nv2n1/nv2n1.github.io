---
title: "ec_strvec_val(3)"
name: "ec_strvec_val"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_strvec_val/"
description: "ec_strvec_val – Get a string element from a vector."
---

<p>ec_strvec_val – Get a string element from a vector.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/strvec.h&gt;
const char * ec_strvec_val(
    const struct ec_strvec   *strvec,  /* The pointer to the string vector. */
    size_t                    idx      /* The index of the string to get. */
);</code></pre><h2>RETURN VALUE</h2>
<p>The string stored at given index, or NULL on error (strvec is NULL or invalid index).</p> <h2>SEE ALSO</h2>
<p><i>ec_strvec_set_attrs</i>(3), <i>ec_strvec_del_last</i>(3), <i>ec_strvec_cmp</i>(3), <i>ec_strvec_sort</i>(3), <i>ec_strvec_from_array</i>(3), <i>ec_strvec_get_attrs</i>(3), <i>ec_strvec_dup</i>(3), <i>ec_strvec_set</i>(3), <i>ec_strvec_len</i>(3), <i>ec_strvec_dump</i>(3), <i>ec_strvec_sh_lex_str</i>(3), <i>ec_strvec_add</i>(3), <i>ec_strvec_free</i>(3), <i>ec_strvec</i>(3), <i>ec_strvec_ndup</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>

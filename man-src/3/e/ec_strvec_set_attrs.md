---
title: "ec_strvec_set_attrs(3)"
name: "ec_strvec_set_attrs"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_strvec_set_attrs/"
description: "ec_strvec_set_attrs – Set the attributes of a vector element."
---

<p>ec_strvec_set_attrs – Set the attributes of a vector element.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/strvec.h&gt;
int ec_strvec_set_attrs(
    struct ec_strvec   *strvec,  /* The pointer to the string vector. */
    size_t              idx,     /* The index of the string to get. */
    struct ec_dict     *attrs    /* The attributes to be set. */
);</code></pre><h2>RETURN VALUE</h2>
<p>0 on success, -1 on error (errno is set). On error, attrs are freed and must not be used by the caller.</p> <h2>SEE ALSO</h2>
<p><i>ec_strvec_del_last</i>(3), <i>ec_strvec_val</i>(3), <i>ec_strvec_cmp</i>(3), <i>ec_strvec_sort</i>(3), <i>ec_strvec_from_array</i>(3), <i>ec_strvec_get_attrs</i>(3), <i>ec_strvec_dup</i>(3), <i>ec_strvec_set</i>(3), <i>ec_strvec_len</i>(3), <i>ec_strvec_dump</i>(3), <i>ec_strvec_sh_lex_str</i>(3), <i>ec_strvec_add</i>(3), <i>ec_strvec_free</i>(3), <i>ec_strvec</i>(3), <i>ec_strvec_ndup</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>

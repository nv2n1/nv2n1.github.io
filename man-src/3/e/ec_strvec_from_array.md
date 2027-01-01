---
title: "ec_strvec_from_array(3)"
name: "ec_strvec_from_array"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_strvec_from_array/"
description: "ec_strvec_from_array – Allocate a new string vector."
---

<p>ec_strvec_from_array – Allocate a new string vector.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/strvec.h&gt;
struct ec_strvec * ec_strvec_from_array(
    const char *const   *strarr,  /* The array of const strings. */
    size_t               n        /* The number of strings in the array. */
);</code></pre><h2>DESCRIPTION</h2>
<p>The string vector is initialized with the array of const strings passed as arguments.</p> <h2>RETURN VALUE</h2>
<p>The new strvec object, or NULL on error (errno is set).</p> <h2>SEE ALSO</h2>
<p><i>ec_strvec_set_attrs</i>(3), <i>ec_strvec_del_last</i>(3), <i>ec_strvec_val</i>(3), <i>ec_strvec_cmp</i>(3), <i>ec_strvec_sort</i>(3), <i>ec_strvec_get_attrs</i>(3), <i>ec_strvec_dup</i>(3), <i>ec_strvec_set</i>(3), <i>ec_strvec_len</i>(3), <i>ec_strvec_dump</i>(3), <i>ec_strvec_sh_lex_str</i>(3), <i>ec_strvec_add</i>(3), <i>ec_strvec_free</i>(3), <i>ec_strvec</i>(3), <i>ec_strvec_ndup</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>

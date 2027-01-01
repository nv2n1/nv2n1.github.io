---
title: "ec_strvec_cmp(3)"
name: "ec_strvec_cmp"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_strvec_cmp/"
description: "ec_strvec_cmp – Compare two string vectors."
---

<p>ec_strvec_cmp – Compare two string vectors.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/strvec.h&gt;
int ec_strvec_cmp(
    const struct ec_strvec   *strvec1,  /* The pointer to the first string vector. */
    const struct ec_strvec   *strvec2   /* The pointer to the second string vector. */
);</code></pre><h2>RETURN VALUE</h2>
<p>0 if the string vectors are equal.</p> <h2>SEE ALSO</h2>
<p><i>ec_strvec_set_attrs</i>(3), <i>ec_strvec_del_last</i>(3), <i>ec_strvec_val</i>(3), <i>ec_strvec_sort</i>(3), <i>ec_strvec_from_array</i>(3), <i>ec_strvec_get_attrs</i>(3), <i>ec_strvec_dup</i>(3), <i>ec_strvec_set</i>(3), <i>ec_strvec_len</i>(3), <i>ec_strvec_dump</i>(3), <i>ec_strvec_sh_lex_str</i>(3), <i>ec_strvec_add</i>(3), <i>ec_strvec_free</i>(3), <i>ec_strvec</i>(3), <i>ec_strvec_ndup</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>

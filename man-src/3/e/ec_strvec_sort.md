---
title: "ec_strvec_sort(3)"
name: "ec_strvec_sort"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_strvec_sort/"
description: "ec_strvec_sort – Sort the string vector."
---

<p>ec_strvec_sort – Sort the string vector.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/strvec.h&gt;
void ec_strvec_sort(
    struct ec_strvec                       *strvec,   /* The pointer to the first string vector. */
    int(*)(const char *s1, const char *s2)  str_cmp   /* The sort function to use. If NULL, use strcmp. */
);</code></pre><h2>DESCRIPTION</h2>
<p>Attributes are not compared.</p> <h2>SEE ALSO</h2>
<p><i>ec_strvec_set_attrs</i>(3), <i>ec_strvec_del_last</i>(3), <i>ec_strvec_val</i>(3), <i>ec_strvec_cmp</i>(3), <i>ec_strvec_from_array</i>(3), <i>ec_strvec_get_attrs</i>(3), <i>ec_strvec_dup</i>(3), <i>ec_strvec_set</i>(3), <i>ec_strvec_len</i>(3), <i>ec_strvec_dump</i>(3), <i>ec_strvec_sh_lex_str</i>(3), <i>ec_strvec_add</i>(3), <i>ec_strvec_free</i>(3), <i>ec_strvec</i>(3), <i>ec_strvec_ndup</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>

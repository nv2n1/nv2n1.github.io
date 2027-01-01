---
title: "ec_strvec_add(3)"
name: "ec_strvec_add"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_strvec_add/"
description: "ec_strvec_add – Add a string in a vector."
---

<p>ec_strvec_add – Add a string in a vector.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/strvec.h&gt;
int ec_strvec_add(
    struct ec_strvec   *strvec,  /* The pointer to the string vector. */
    const char         *s        /* The string to be added at the end of the vector. */
);</code></pre><h2>RETURN VALUE</h2>
<p>0 on success or -1 on error (errno is set).</p> <h2>SEE ALSO</h2>
<p><i>ec_strvec_set_attrs</i>(3), <i>ec_strvec_del_last</i>(3), <i>ec_strvec_val</i>(3), <i>ec_strvec_cmp</i>(3), <i>ec_strvec_sort</i>(3), <i>ec_strvec_from_array</i>(3), <i>ec_strvec_get_attrs</i>(3), <i>ec_strvec_dup</i>(3), <i>ec_strvec_set</i>(3), <i>ec_strvec_len</i>(3), <i>ec_strvec_dump</i>(3), <i>ec_strvec_sh_lex_str</i>(3), <i>ec_strvec_free</i>(3), <i>ec_strvec</i>(3), <i>ec_strvec_ndup</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>

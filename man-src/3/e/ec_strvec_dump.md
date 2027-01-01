---
title: "ec_strvec_dump(3)"
name: "ec_strvec_dump"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_strvec_dump/"
description: "ec_strvec_dump – Dump a string vector."
---

<p>ec_strvec_dump – Dump a string vector.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/strvec.h&gt;
void ec_strvec_dump(
    FILE                     *out,     /* The stream where the dump is sent. */
    const struct ec_strvec   *strvec   /* The pointer to the string vector. */
);</code></pre><h2>SEE ALSO</h2>
<p><i>ec_strvec_set_attrs</i>(3), <i>ec_strvec_del_last</i>(3), <i>ec_strvec_val</i>(3), <i>ec_strvec_cmp</i>(3), <i>ec_strvec_sort</i>(3), <i>ec_strvec_from_array</i>(3), <i>ec_strvec_get_attrs</i>(3), <i>ec_strvec_dup</i>(3), <i>ec_strvec_set</i>(3), <i>ec_strvec_len</i>(3), <i>ec_strvec_sh_lex_str</i>(3), <i>ec_strvec_add</i>(3), <i>ec_strvec_free</i>(3), <i>ec_strvec</i>(3), <i>ec_strvec_ndup</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>

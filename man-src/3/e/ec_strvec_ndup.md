---
title: "ec_strvec_ndup(3)"
name: "ec_strvec_ndup"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_strvec_ndup/"
description: "ec_strvec_ndup – Duplicate a part of a string vector."
---

<p>ec_strvec_ndup – Duplicate a part of a string vector.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/strvec.h&gt;
struct ec_strvec * ec_strvec_ndup(
    const struct ec_strvec   *strvec,  /* The pointer to the string vector. */
    size_t                    off,     /* The index of the first string to duplicate. */
    size_t                    len      /* The number of strings to duplicate. */
);</code></pre><h2>DESCRIPTION</h2>
<p>Attributes are duplicated if any.</p> <h2>RETURN VALUE</h2>
<p>The duplicated strvec object, or NULL on error (errno is set).</p> <h2>SEE ALSO</h2>
<p><i>ec_strvec_set_attrs</i>(3), <i>ec_strvec_del_last</i>(3), <i>ec_strvec_val</i>(3), <i>ec_strvec_cmp</i>(3), <i>ec_strvec_sort</i>(3), <i>ec_strvec_from_array</i>(3), <i>ec_strvec_get_attrs</i>(3), <i>ec_strvec_dup</i>(3), <i>ec_strvec_set</i>(3), <i>ec_strvec_len</i>(3), <i>ec_strvec_dump</i>(3), <i>ec_strvec_sh_lex_str</i>(3), <i>ec_strvec_add</i>(3), <i>ec_strvec_free</i>(3), <i>ec_strvec</i>(3),</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>

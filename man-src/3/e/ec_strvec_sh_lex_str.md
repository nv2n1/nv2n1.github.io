---
title: "ec_strvec_sh_lex_str(3)"
name: "ec_strvec_sh_lex_str"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_strvec_sh_lex_str/"
description: "ec_strvec_sh_lex_str – Split a string into multiple tokens following basic shell lexing rules."
---

<p>ec_strvec_sh_lex_str – Split a string into multiple tokens following basic shell lexing rules.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/strvec.h&gt;
struct ec_strvec * ec_strvec_sh_lex_str(
    const char       *str,             /* The string to split. */
    ec_strvec_flag_t  flags,           /* Options for controlling behavior. */
    /*
     * If not NULL and if the provided string has an unterminated quote. The
     * opening quote will be stored here.
     */
    char             *unclosed_quote
);</code></pre><h2>STRUCTURES</h2>
<pre><b></b>
<b>enum ec_strvec_flag_t {</b>
<b></b>
<b></b>
<b>    </b><b>  </b><b></b><i>EC_STRVEC_STRICT</i><b>;</b>
<b></b><b></b>
<b>    </b><b>  </b><b></b><i>EC_STRVEC_TRAILSP</i><b>;</b>
<b>};</b>
<b></b><i></i></pre> <h2>RETURN VALUE</h2>
<p>The new strvec object, or NULL on error (errno is set).</p> <h2>SEE ALSO</h2>
<p><i>ec_strvec_set_attrs</i>(3), <i>ec_strvec_del_last</i>(3), <i>ec_strvec_val</i>(3), <i>ec_strvec_cmp</i>(3), <i>ec_strvec_sort</i>(3), <i>ec_strvec_from_array</i>(3), <i>ec_strvec_get_attrs</i>(3), <i>ec_strvec_dup</i>(3), <i>ec_strvec_set</i>(3), <i>ec_strvec_len</i>(3), <i>ec_strvec_dump</i>(3), <i>ec_strvec_add</i>(3), <i>ec_strvec_free</i>(3), <i>ec_strvec</i>(3), <i>ec_strvec_ndup</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>

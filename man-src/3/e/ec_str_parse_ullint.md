---
title: "ec_str_parse_ullint(3)"
name: "ec_str_parse_ullint"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_str_parse_ullint/"
description: "ec_str_parse_ullint – Parse a string for an unsigned integer."
---

<p>ec_str_parse_ullint – Parse a string for an unsigned integer.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/string.h&gt;
int ec_str_parse_ullint(
    const char   *str,   /* The string to parse. */
    unsigned int  base,  /* The base (0 means "guess"). */
    uint64_t      min,   /* The minimum allowed value. */
    uint64_t      max,   /* The maximum allowed value. */
    uint64_t     *val    /* The pointer to the value to be set on success. */
);</code></pre><h2>RETURN VALUE</h2>
<p>On success, return 0. Otherwise, return -1 and set errno.</p> <h2>SEE ALSO</h2>
<p><i>ec_str_parse_llint</i>(3), <i>ec_str_startswith</i>(3), <i>ec_str_is_space</i>(3), <i>ec_strcmp_count</i>(3), <i>ec_str_quote</i>(3), <i>ec_str_wrap</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>

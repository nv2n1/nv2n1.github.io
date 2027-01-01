---
title: "ec_str_wrap(3)"
name: "ec_str_wrap"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_str_wrap/"
description: "ec_str_wrap – Wrap a text to a maximum number of columns."
---

<p>ec_str_wrap – Wrap a text to a maximum number of columns.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/string.h&gt;
char * ec_str_wrap(
    const char   *str,        /* The input text. */
    size_t        max_cols,   /* The maximum number of columns. */
    /*
     * The number of already consumed columns on the first line, filled with
     * padding in other lines.
     */
    size_t        start_off
);</code></pre><h2>RETURN VALUE</h2>
<p>An allocated string containing the wrapped text. It must be freed by the user using free().</p> <h2>SEE ALSO</h2>
<p><i>ec_str_parse_llint</i>(3), <i>ec_str_startswith</i>(3), <i>ec_str_is_space</i>(3), <i>ec_strcmp_count</i>(3), <i>ec_str_parse_ullint</i>(3), <i>ec_str_quote</i>(3),</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>

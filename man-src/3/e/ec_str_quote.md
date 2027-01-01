---
title: "ec_str_quote(3)"
name: "ec_str_quote"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_str_quote/"
description: "ec_str_quote – Quote a string, escaping nested quotes."
---

<p>ec_str_quote – Quote a string, escaping nested quotes.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/string.h&gt;
char * ec_str_quote(
    const char   *str,    /* The string to quote. */
    /*
     * The quote character to use: usually " or ' but can be anything. If 0,
     * select between " or ' automatically.
     */
    char          quote,
    /*
     * If true, always add quotes, else add them only if the string contains
     * spaces or quotes.
     */
    bool          force
);</code></pre><h2>RETURN VALUE</h2>
<p>An allocated string, that must be freed by the caller using free().</p> <h2>SEE ALSO</h2>
<p><i>ec_str_parse_llint</i>(3), <i>ec_str_startswith</i>(3), <i>ec_str_is_space</i>(3), <i>ec_strcmp_count</i>(3), <i>ec_str_parse_ullint</i>(3), <i>ec_str_wrap</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>

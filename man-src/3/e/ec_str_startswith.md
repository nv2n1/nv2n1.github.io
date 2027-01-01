---
title: "ec_str_startswith(3)"
name: "ec_str_startswith"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_str_startswith/"
description: "ec_str_startswith – Return 1 if the string starts with the given prefix."
---

<p>ec_str_startswith – Return 1 if the string starts with the given prefix.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/string.h&gt;
int ec_str_startswith(
    const char   *s,
    const char   *beginning
);</code></pre><h2>SEE ALSO</h2>
<p><i>ec_str_parse_llint</i>(3), <i>ec_str_is_space</i>(3), <i>ec_strcmp_count</i>(3), <i>ec_str_parse_ullint</i>(3), <i>ec_str_quote</i>(3), <i>ec_str_wrap</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>

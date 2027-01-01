---
title: "ec_strcmp_count(3)"
name: "ec_strcmp_count"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_strcmp_count/"
description: "ec_strcmp_count – Count the number of identical characters at the beginning of two strings."
---

<p>ec_strcmp_count – Count the number of identical characters at the beginning of two strings.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/string.h&gt;
size_t ec_strcmp_count(
    const char   *s1,
    const char   *s2
);</code></pre><h2>SEE ALSO</h2>
<p><i>ec_str_parse_llint</i>(3), <i>ec_str_startswith</i>(3), <i>ec_str_is_space</i>(3), <i>ec_str_parse_ullint</i>(3), <i>ec_str_quote</i>(3), <i>ec_str_wrap</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>

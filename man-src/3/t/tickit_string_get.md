---
title: "tickit_string_get(3)"
name: "tickit_string_get"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_string_get/"
description: "tickit_string_get – obtain the characters from a counted string"
---

<p>tickit_string_get – obtain the characters from a counted string</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
const char *tickit_string_get(const TickitString *s);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_string_get</b>() returns a pointer to the actual stored character buffer within the counted string instance. This should be considered immutable; the caller must not modify this buffer.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_string_get</b>() returns a NUL-terminated string pointer.</p> <h2>SEE ALSO</h2>
<p><b>tickit_string_new</b>(3), <b>tickit_string_len</b>(3), <b>tickit_string</b>(7), <b>tickit</b>(7)</p>

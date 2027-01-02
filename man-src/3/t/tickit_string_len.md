---
title: "tickit_string_len(3)"
name: "tickit_string_len"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_string_len/"
description: "tickit_string_get – query the length of a counted string"
---

<p>tickit_string_get – query the length of a counted string</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
size_t tickit_string_len(const TickitString *s);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_string_len</b>() returns the size in bytes of the stored character buffer within the counted string instance.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_string_len</b>() returns a size in bytes.</p> <h2>SEE ALSO</h2>
<p><b>tickit_string_new</b>(3), <b>tickit_string_get</b>(3), <b>tickit_string</b>(7), <b>tickit</b>(7)</p>

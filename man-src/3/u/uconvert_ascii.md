---
title: "uconvert_ascii(3)"
name: "uconvert_ascii"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uconvert_ascii/"
description: "uconvert_ascii – Converts string from ASCII into the current format. Allegro game programming library."
---

<p>uconvert_ascii – Converts string from ASCII into the current format. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
char *uconvert_ascii(const char *s, char buf[]);</code></pre><h2>DESCRIPTION</h2>
<p>Helper macro for converting strings from ASCII into the current encoding format. Expands to uconvert(s, U_ASCII, buf, U_CURRENT, sizeof(buf)).</p>
 <h2>SEE ALSO</h2>
<p><b>uconvert</b>(3alleg4), <b>exunicod</b>(3alleg4)</p>

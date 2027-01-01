---
title: "uconvert_toascii(3)"
name: "uconvert_toascii"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uconvert_toascii/"
description: "uconvert_toascii – Converts strings from the current format into ASCII. Allegro game programming library."
---

<p>uconvert_toascii – Converts strings from the current format into ASCII. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
char *uconvert_toascii(const char *s, char buf[]);</code></pre><h2>DESCRIPTION</h2>
<p>Helper macro for converting strings from the current encoding format into ASCII. Expands to uconvert(s, U_CURRENT, buf, U_ASCII, sizeof(buf)).</p>
 <h2>SEE ALSO</h2>
<p><b>uconvert</b>(3alleg4)</p>

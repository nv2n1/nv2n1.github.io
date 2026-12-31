---
title: "ustrzncpy(3)"
name: "ustrzncpy"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ustrzncpy/"
description: "ustrzncpy – Copies a string into another one, specifying size. Allegro game programming library."
---

<p>ustrzncpy – Copies a string into another one, specifying size. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
char *ustrzncpy(char *dest, int size, const char *src, int n);</code></pre><h2>DESCRIPTION</h2>
<p>This function is like ustrzcpy() except that no more than `n' characters from `src' are copied into `dest' whose length in bytes is specified by `size' and which is guaranteed to be null-terminated even if `src' is bigger than `size'. If `src' is shorter than `n' characters, null characters are appended to `dest' as padding until `n' characters have been written. In any case, `dest' is guaranteed to be null-terminated.</p>
<p>Note that, even for empty strings, your destination string must have at least enough bytes to store the terminating null character of the string, and your parameter `size' must reflect this. Otherwise, the debug version of Allegro will abort at an assertion, and the release version of Allegro will overrun the destination buffer.</p> <h2>RETURN VALUE</h2>
<p>The return value is the value of `dest'.</p>
 <h2>SEE ALSO</h2>
<p><b>uconvert</b>(3alleg4), <b>ustrzcpy</b>(3alleg4), <b>ustrncpy</b>(3alleg4), <b>exkeys</b>(3alleg4)</p>

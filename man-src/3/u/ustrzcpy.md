---
title: "ustrzcpy(3)"
name: "ustrzcpy"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ustrzcpy/"
description: "ustrzcpy – Copies a string into another one, specifying size. Allegro game programming library."
---

<p>ustrzcpy – Copies a string into another one, specifying size. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
char *ustrzcpy(char *dest, int size, const char *src);</code></pre><h2>DESCRIPTION</h2>
<p>This function copies `src' (including the terminating null character) into `dest', whose length in bytes is specified by `size' and which is guaranteed to be null-terminated even if `src' is bigger than `size'.</p>
<p>Note that, even for empty strings, your destination string must have at least enough bytes to store the terminating null character of the string, and your parameter `size' must reflect this. Otherwise, the debug version of Allegro will abort at an assertion, and the release version of Allegro will overrun the destination buffer.</p> <h2>RETURN VALUE</h2>
<p>Returns the value of `dest'.</p>
 <h2>SEE ALSO</h2>
<p><b>uconvert</b>(3alleg4), <b>ustrcpy</b>(3alleg4), <b>ustrzncpy</b>(3alleg4), <b>ex3buf</b>(3alleg4), <b>exgui</b>(3alleg4)</p>

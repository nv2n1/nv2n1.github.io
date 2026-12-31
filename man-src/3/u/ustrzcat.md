---
title: "ustrzcat(3)"
name: "ustrzcat"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ustrzcat/"
description: "ustrzcat – Concatenates a string to another one, specifying size. Allegro game programming library."
---

<p>ustrzcat – Concatenates a string to another one, specifying size. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
char *ustrzcat(char *dest, int size, const char *src);</code></pre><h2>DESCRIPTION</h2>
<p>This function concatenates `src' to the end of `dest', whose length in bytes is specified by `size' and which is guaranteed to be null-terminated even when `src' is bigger than `size'.</p>
<p>Note that, even for empty strings, your destination string must have at least enough bytes to store the terminating null character of the string, and your parameter `size' must reflect this. Otherwise, the debug version of Allegro will abort at an assertion, and the release version of Allegro will overrun the destination buffer.</p> <h2>RETURN VALUE</h2>
<p>Returns the value of `dest'.</p>
 <h2>SEE ALSO</h2>
<p><b>uconvert</b>(3alleg4), <b>ustrcat</b>(3alleg4), <b>ustrzncat</b>(3alleg4), <b>exgui</b>(3alleg4)</p>

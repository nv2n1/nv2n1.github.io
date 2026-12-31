---
title: "ustrncpy(3)"
name: "ustrncpy"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ustrncpy/"
description: "ustrncpy – Copies a string into another one, specifying size. Allegro game programming library."
---

<p>ustrncpy – Copies a string into another one, specifying size. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
char *ustrncpy(char *dest, const char *src, int n);</code></pre><h2>DESCRIPTION</h2>
<p>This function is like ustrcpy() except that no more than `n' characters from `src' are copied into `dest'. If `src' is shorter than `n' characters, null characters are appended to `dest' as padding until `n' characters have been written.</p>
<p>Note that if `src' is longer than `n' characters, `dest' will not be null-terminated.</p> <h2>RETURN VALUE</h2>
<p>The return value is the value of `dest'.</p>
 <h2>SEE ALSO</h2>
<p><b>uconvert</b>(3alleg4), <b>ustrcpy</b>(3alleg4), <b>ustrzncpy</b>(3alleg4)</p>

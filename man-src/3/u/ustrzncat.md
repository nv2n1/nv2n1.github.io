---
title: "ustrzncat(3)"
name: "ustrzncat"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ustrzncat/"
description: "ustrzncat – Concatenates a string to another one, specifying size. Allegro game programming library."
---

<p>ustrzncat – Concatenates a string to another one, specifying size. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
char *ustrzncat(char *dest, int size, const char *src, int n);</code></pre><h2>DESCRIPTION</h2>
<p>This function is like ustrzcat() except that no more than `n' characters from `src' are appended to the end of `dest'. If the terminating null character in `src' is reached before `n' characters have been written, the null character is copied, but no other characters are written. Note that `dest' is guaranteed to be null-terminated.</p> <h2>RETURN VALUE</h2>
<p>The return value is the value of `dest'.</p>
 <h2>SEE ALSO</h2>
<p><b>uconvert</b>(3alleg4), <b>ustrzcat</b>(3alleg4), <b>ustrncat</b>(3alleg4)</p>

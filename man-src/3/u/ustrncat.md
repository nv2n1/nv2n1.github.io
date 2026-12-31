---
title: "ustrncat(3)"
name: "ustrncat"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ustrncat/"
description: "ustrncat – Concatenates a string to another one, specifying size. Allegro game programming library."
---

<p>ustrncat – Concatenates a string to another one, specifying size. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
char *ustrncat(char *dest, const char *src, int n);</code></pre><h2>DESCRIPTION</h2>
<p>This function is like ustrcat() except that no more than `n' characters from `src' are appended to the end of `dest'. If the terminating null character in `src' is reached before `n' characters have been written, the null character is copied, but no other characters are written. If `n' characters are written before a terminating null is encountered, the function appends its own null character to `dest', so that `n+1' characters are written. You should try to avoid this function because it is very easy to overflow the destination buffer. Use ustrzncat instead.</p> <h2>RETURN VALUE</h2>
<p>The return value is the value of `dest'.</p>
 <h2>SEE ALSO</h2>
<p><b>uconvert</b>(3alleg4), <b>ustrcat</b>(3alleg4), <b>ustrzncat</b>(3alleg4)</p>

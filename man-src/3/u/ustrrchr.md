---
title: "ustrrchr(3)"
name: "ustrrchr"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ustrrchr/"
description: "ustrrchr – Finds the last occurrence of a character in a string. Allegro game programming library."
---

<p>ustrrchr – Finds the last occurrence of a character in a string. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
char *ustrrchr(const char *s, int c);</code></pre><h2>DESCRIPTION</h2>
<p>Finds the last occurrence of the character `c' in the string `s'. Example:</p>

<pre>   char *p = ustrrchr(&quot;one,two,three,four&quot;, ',');</pre> <h2>RETURN VALUE</h2>
<p>Returns a pointer for the last occurrence of `c' in `s', or NULL if no match was found.</p>
 <h2>SEE ALSO</h2>
<p><b>uconvert</b>(3alleg4), <b>ustrchr</b>(3alleg4), <b>ustrstr</b>(3alleg4), <b>ustrpbrk</b>(3alleg4), <b>ustrtok</b>(3alleg4)</p>

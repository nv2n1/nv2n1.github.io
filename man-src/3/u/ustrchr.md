---
title: "ustrchr(3)"
name: "ustrchr"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ustrchr/"
description: "ustrchr – Finds the first occurrence of a character in a string. Allegro game programming library."
---

<p>ustrchr – Finds the first occurrence of a character in a string. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
char *ustrchr(const char *s, int c);</code></pre><h2>DESCRIPTION</h2>
<p>Finds the first occurrence of the character `c' in the string `s'. Example:</p>

<pre>   char *p = ustrchr(&quot;one,two,three,four&quot;, ',');</pre> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the first occurrence of `c' in `s', or NULL if no match was found. Note that if `c' is NULL, this will return a pointer to the end of the string.</p>
 <h2>SEE ALSO</h2>
<p><b>uconvert</b>(3alleg4), <b>ustrrchr</b>(3alleg4), <b>ustrstr</b>(3alleg4), <b>ustrpbrk</b>(3alleg4), <b>ustrtok</b>(3alleg4)</p>

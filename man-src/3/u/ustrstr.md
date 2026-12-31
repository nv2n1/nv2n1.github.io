---
title: "ustrstr(3)"
name: "ustrstr"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ustrstr/"
description: "ustrstr – Finds the first occurrence of a string in another one. Allegro game programming library."
---

<p>ustrstr – Finds the first occurrence of a string in another one. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
char *ustrstr(const char *s1, const char *s2);</code></pre><h2>DESCRIPTION</h2>
<p>This function finds the first occurrence of string `s2' in string `s1'. Example:</p>

<pre>   char *p = ustrstr(&quot;hello world&quot;, &quot;world&quot;);</pre> <h2>RETURN VALUE</h2>
<p>Returns a pointer within `s1', or NULL if `s2' wasn't found.</p>
 <h2>SEE ALSO</h2>
<p><b>uconvert</b>(3alleg4), <b>ustrchr</b>(3alleg4), <b>ustrrchr</b>(3alleg4), <b>ustrpbrk</b>(3alleg4), <b>ustrtok</b>(3alleg4)</p>

---
title: "ustrpbrk(3)"
name: "ustrpbrk"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ustrpbrk/"
description: "ustrpbrk – Finds the first character that matches any in a set. Allegro game programming library."
---

<p>ustrpbrk – Finds the first character that matches any in a set. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
char *ustrpbrk(const char *s, const char *set);</code></pre><h2>DESCRIPTION</h2>
<p>This function finds the first character in `s' that matches any character in `set'. Example:</p>

<pre>   char *p = ustrpbrk(&quot;one,two-three.four&quot;, &quot;-. &quot;);</pre> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the first match, or NULL if none are found.</p>
 <h2>SEE ALSO</h2>
<p><b>uconvert</b>(3alleg4), <b>ustrchr</b>(3alleg4), <b>ustrrchr</b>(3alleg4), <b>ustrstr</b>(3alleg4), <b>ustrtok</b>(3alleg4)</p>

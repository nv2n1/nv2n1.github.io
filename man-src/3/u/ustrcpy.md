---
title: "ustrcpy(3)"
name: "ustrcpy"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ustrcpy/"
description: "ustrcpy – Copies a string into another one. Allegro game programming library."
---

<p>ustrcpy – Copies a string into another one. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
char *ustrcpy(char *dest, const char *src);</code></pre><h2>DESCRIPTION</h2>
<p>This function copies `src' (including the terminating null character into `dest'. You should try to avoid this function because it is very easy to overflow the destination buffer. Use ustrzcpy instead.</p> <h2>RETURN VALUE</h2>
<p>Returns the value of dest.</p>
 <h2>SEE ALSO</h2>
<p><b>uconvert</b>(3alleg4), <b>ustrzcpy</b>(3alleg4), <b>ustrncpy</b>(3alleg4), <b>exunicod</b>(3alleg4)</p>

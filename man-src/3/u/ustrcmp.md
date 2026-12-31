---
title: "ustrcmp(3)"
name: "ustrcmp"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ustrcmp/"
description: "ustrcmp – Compares two strings. Allegro game programming library."
---

<p>ustrcmp – Compares two strings. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int ustrcmp(const char *s1, const char *s2);</code></pre><h2>DESCRIPTION</h2>
<p>This function compares `s1' and `s2'.</p> <h2>RETURN VALUE</h2>
<p>Returns zero if the strings are equal, a positive number if `s1' comes after `s2' in the ASCII collating sequence, else a negative number.</p>
 <h2>SEE ALSO</h2>
<p><b>uconvert</b>(3alleg4), <b>ustrsize</b>(3alleg4), <b>ustrsizez</b>(3alleg4), <b>ustrncmp</b>(3alleg4), <b>ustricmp</b>(3alleg4), <b>ustrnicmp</b>(3alleg4)</p>

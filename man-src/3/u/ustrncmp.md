---
title: "ustrncmp(3)"
name: "ustrncmp"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ustrncmp/"
description: "ustrncmp – Compares up to n letters of two strings. Allegro game programming library."
---

<p>ustrncmp – Compares up to n letters of two strings. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int ustrncmp(const char *s1, const char *s2, int n);</code></pre><h2>DESCRIPTION</h2>
<p>This function compares up to `n' characters of `s1' and `s2'. Example:</p>

<pre>   if (ustrncmp(prefix, long_string, ustrlen(prefix)) == 0) {
      /* long_string starts with prefix */
   }</pre> <h2>RETURN VALUE</h2>
<p>Returns zero if the substrings are equal, a positive number if `s1' comes after `s2' in the ASCII collating sequence, else a negative number.</p>
 <h2>SEE ALSO</h2>
<p><b>uconvert</b>(3alleg4), <b>ustrsize</b>(3alleg4), <b>ustrsizez</b>(3alleg4), <b>ustrcmp</b>(3alleg4), <b>ustricmp</b>(3alleg4), <b>ustrnicmp</b>(3alleg4)</p>

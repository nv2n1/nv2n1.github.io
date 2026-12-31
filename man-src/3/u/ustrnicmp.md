---
title: "ustrnicmp(3)"
name: "ustrnicmp"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ustrnicmp/"
description: "ustrnicmp – Compares up to n letters of two strings ignoring case. Allegro game programming library."
---

<p>ustrnicmp – Compares up to n letters of two strings ignoring case. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int ustrnicmp(const char *s1, const char *s2, int n);</code></pre><h2>DESCRIPTION</h2>
<p>This function compares up to `n' characters of `s1' and `s2', ignoring case. Example:</p>

<pre>   if (ustrnicmp(prefix, long_string, ustrlen(prefix)) == 0) {
      /* long_string starts with prefix (ignoring case) */
   }</pre> <h2>RETURN VALUE</h2>
<p>Returns zero if the strings are equal, a positive number if `s1' comes after `s2' in the ASCII collating sequence, else a negative number.</p>
 <h2>SEE ALSO</h2>
<p><b>uconvert</b>(3alleg4), <b>ustrsize</b>(3alleg4), <b>ustrsizez</b>(3alleg4), <b>ustricmp</b>(3alleg4), <b>ustrcmp</b>(3alleg4), <b>ustrncmp</b>(3alleg4)</p>

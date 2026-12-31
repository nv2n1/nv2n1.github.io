---
title: "ustricmp(3)"
name: "ustricmp"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ustricmp/"
description: "ustricmp – Compares two strings ignoring case. Allegro game programming library."
---

<p>ustricmp – Compares two strings ignoring case. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int ustricmp(const char *s1, const char *s2);</code></pre><h2>DESCRIPTION</h2>
<p>This function compares `s1' and `s2', ignoring case. Example:</p>

<pre>   if (ustricmp(string, user_input) == 0) {
      /* string and user_input are equal (ignoring case) */
   }</pre> <h2>RETURN VALUE</h2>
<p>Returns zero if the strings are equal, a positive number if `s1' comes after `s2' in the ASCII collating sequence, else a negative number.</p>
 <h2>SEE ALSO</h2>
<p><b>uconvert</b>(3alleg4), <b>ustrsize</b>(3alleg4), <b>ustrsizez</b>(3alleg4), <b>ustrnicmp</b>(3alleg4), <b>ustrcmp</b>(3alleg4), <b>ustrncmp</b>(3alleg4), <b>exconfig</b>(3alleg4)</p>

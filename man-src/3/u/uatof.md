---
title: "uatof(3)"
name: "uatof"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uatof/"
description: "uatof – Converts a string into a double. Allegro game programming library."
---

<p>uatof – Converts a string into a double. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
double uatof(const char *s);</code></pre><h2>DESCRIPTION</h2>
<p>Convert as much of the string as possible to an equivalent double precision real number. This function is almost like `ustrtod(s, NULL)'.</p> <h2>RETURN VALUE</h2>
<p>Returns the equivalent value, or zero if the string does not represent a number.</p>
 <h2>SEE ALSO</h2>
<p><b>uconvert</b>(3alleg4), <b>ustrtol</b>(3alleg4), <b>ustrtod</b>(3alleg4)</p>

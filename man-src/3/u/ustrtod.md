---
title: "ustrtod(3)"
name: "ustrtod"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ustrtod/"
description: "ustrtod – Converts a string into a floating point number. Allegro game programming library."
---

<p>ustrtod – Converts a string into a floating point number. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
double ustrtod(const char *s, char **endp);</code></pre><h2>DESCRIPTION</h2>
<p>This function converts as many characters of `s' that look like a floating point number into one, and sets `*endp' to point to the first unused character, if `endp' is not a NULL pointer. Example:</p>

<pre>   char *endp, *string = &quot;456.203 askdfg&quot;;
   double number = ustrtod(string, &amp;endp);</pre> <h2>RETURN VALUE</h2>
<p>Returns the string converted as a value of type `double'. If nothing was converted, returns zero with *endp pointing to the beginning of s.</p>
 <h2>SEE ALSO</h2>
<p><b>uconvert</b>(3alleg4), <b>ustrtol</b>(3alleg4), <b>uatof</b>(3alleg4)</p>

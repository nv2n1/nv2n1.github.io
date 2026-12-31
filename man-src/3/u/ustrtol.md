---
title: "ustrtol(3)"
name: "ustrtol"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ustrtol/"
description: "ustrtol – Converts a string into an integer. Allegro game programming library."
---

<p>ustrtol – Converts a string into an integer. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
long ustrtol(const char *s, char **endp, int base);</code></pre><h2>DESCRIPTION</h2>
<p>This function converts the initial part of `s' to a signed integer, setting `*endp' to point to the first unused character, if `endp' is not a NULL pointer. The `base' argument indicates what base the digits (or letters) should be treated as. If `base' is zero, the base is determined by looking for `0x', `0X', or `0' as the first part of the string, and sets the base used to 16, 16, or 8 if it finds one. The default base is 10 if none of those prefixes are found. Example:</p>

<pre>   char *endp, *string = &quot;456.203 askdfg&quot;;
   int number = ustrtol(string, &amp;endp, 10);</pre> <h2>RETURN VALUE</h2>
<p>Returns the string converted as a value of type `long int'. If nothing was converted, returns zero with `*endp' pointing to the beginning of `s'.</p>
 <h2>SEE ALSO</h2>
<p><b>uconvert</b>(3alleg4), <b>ustrtod</b>(3alleg4), <b>uatof</b>(3alleg4)</p>

---
title: "uoffset(3)"
name: "uoffset"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uoffset/"
description: "uoffset – Finds the offset of a character in a string. Allegro game programming library."
---

<p>uoffset – Finds the offset of a character in a string. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int uoffset(const char *s, int index);</code></pre><h2>DESCRIPTION</h2>
<p>Finds out the offset (in bytes from the start of the string) of the character at the specified `index' in the string `s'. A zero `index' parameter will return the first character of the string. If `index' is negative, it counts backward from the end of the string, so an `index' of `-1' will return an offset to the last character. Example:</p>

<pre>   int from_third_letter = uoffset(text_string, 2);</pre> <h2>RETURN VALUE</h2>
<p>Returns the offset in bytes to the specified character.</p>
 <h2>SEE ALSO</h2>
<p><b>ugetat</b>(3alleg4), <b>usetat</b>(3alleg4), <b>uinsert</b>(3alleg4), <b>uremove</b>(3alleg4)</p>

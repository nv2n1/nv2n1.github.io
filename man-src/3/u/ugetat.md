---
title: "ugetat(3)"
name: "ugetat"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ugetat/"
description: "ugetat – Finds out the value of a character in a string. Allegro game programming library."
---

<p>ugetat – Finds out the value of a character in a string. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int ugetat(const char *s, int index);</code></pre><h2>DESCRIPTION</h2>
<p>Finds out the character value at the specified `index' in the string. A zero `index' parameter will return the first character of the string. If `index' is negative, it counts backward from the end of the string, so an `index' of `-1' will return the last character of the string. Example:</p>

<pre>   int third_letter = ugetat(text_string, 2);</pre> <h2>RETURN VALUE</h2>
<p>Returns the character value at the specified index in the string.</p>
 <h2>SEE ALSO</h2>
<p><b>uoffset</b>(3alleg4), <b>usetat</b>(3alleg4), <b>uinsert</b>(3alleg4), <b>uremove</b>(3alleg4)</p>

---
title: "uinsert(3)"
name: "uinsert"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uinsert/"
description: "uinsert – Inserts a character in a string. Allegro game programming library."
---

<p>uinsert – Inserts a character in a string. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int uinsert(char *s, int index, int c);</code></pre><h2>DESCRIPTION</h2>
<p>Inserts the character `c' at the specified `index' in the string, sliding the rest of the data along to make room. If `index' is negative, it counts backward from the end of the string. Example:</p>

<pre>   uinsert(text_string, 0, prefix_letter);</pre> <h2>RETURN VALUE</h2>
<p>Returns the number of bytes by which the trailing part of the string was moved.</p>
 <h2>SEE ALSO</h2>
<p><b>uoffset</b>(3alleg4), <b>ugetat</b>(3alleg4), <b>usetat</b>(3alleg4), <b>uremove</b>(3alleg4)</p>

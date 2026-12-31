---
title: "uremove(3)"
name: "uremove"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uremove/"
description: "uremove – Removes a character from a string. Allegro game programming library."
---

<p>uremove – Removes a character from a string. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int uremove(char *s, int index);</code></pre><h2>DESCRIPTION</h2>
<p>Removes the character at the specified `index' within the string, sliding the rest of the data back to fill the gap. If `index' is negative, it counts backward from the end of the string. Example:</p>

<pre>   int length_in_bytes = ustrsizez(text_string);
   ...
   length_in_bytes -= uremove(text_string, -1);</pre> <h2>RETURN VALUE</h2>
<p>Returns the number of bytes by which the trailing part of the string was moved.</p>
 <h2>SEE ALSO</h2>
<p><b>uoffset</b>(3alleg4), <b>ugetat</b>(3alleg4), <b>usetat</b>(3alleg4), <b>uinsert</b>(3alleg4)</p>

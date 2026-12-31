---
title: "usetat(3)"
name: "usetat"
section: "3"
letter: "u"
url: "/docs/linux/man/3-usetat/"
description: "usetat – Replaces a character in a string. Allegro game programming library."
---

<p>usetat – Replaces a character in a string. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int usetat(char *s, int index, int c);</code></pre><h2>DESCRIPTION</h2>
<p>Replaces the character at the specified index in the string with value `c', handling any adjustments for variable width data (ie. if `c' encodes to a different width than the previous value at that location). If `index' is negative, it counts backward from the end of the string. Example:</p>

<pre>   usetat(text_string, 2, letter_a);</pre> <h2>RETURN VALUE</h2>
<p>Returns the number of bytes by which the trailing part of the string was moved. This is of interest only with text encoding formats where characters have a variable length, like UTF-8.</p>
 <h2>SEE ALSO</h2>
<p><b>uoffset</b>(3alleg4), <b>ugetat</b>(3alleg4), <b>uinsert</b>(3alleg4), <b>uremove</b>(3alleg4)</p>

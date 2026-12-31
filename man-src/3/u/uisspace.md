---
title: "uisspace(3)"
name: "uisspace"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uisspace/"
description: "uisspace – Tells if a character is whitespace. Allegro game programming library."
---

<p>uisspace – Tells if a character is whitespace. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int uisspace(int c);</code></pre><h2>DESCRIPTION</h2>
<p>Returns nonzero if `c' is whitespace, that is, carriage return, newline, form feed, tab, vertical tab, or space. Example:</p>

<pre>   for (counter = 0; counter &lt; ustrlen(text_string); counter++) {
      if (uisspace(ugetat(text_string, counter)))
         usetat(text_string, counter, '_');
   }</pre>
 <h2>SEE ALSO</h2>
<p><b>uisdigit</b>(3alleg4), <b>ugetc</b>(3alleg4), <b>usetc</b>(3alleg4), <b>uwidth</b>(3alleg4), <b>ucwidth</b>(3alleg4), <b>uisok</b>(3alleg4)</p>

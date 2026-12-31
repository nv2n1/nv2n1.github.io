---
title: "uisdigit(3)"
name: "uisdigit"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uisdigit/"
description: "uisdigit – Tells if a character is a digit. Allegro game programming library."
---

<p>uisdigit – Tells if a character is a digit. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int uisdigit(int c);</code></pre><h2>DESCRIPTION</h2>
<p>Returns nonzero if `c' is a digit.</p>

<pre>   for (counter = 0; counter &lt; ustrlen(text_string); counter++) {
      if (uisdigit(ugetat(text_string, counter)))
         usetat(text_string, counter, '*');
   }</pre>
 <h2>SEE ALSO</h2>
<p><b>uisspace</b>(3alleg4), <b>ugetc</b>(3alleg4), <b>usetc</b>(3alleg4), <b>uwidth</b>(3alleg4), <b>ucwidth</b>(3alleg4), <b>uisok</b>(3alleg4)</p>

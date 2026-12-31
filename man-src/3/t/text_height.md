---
title: "text_height(3)"
name: "text_height"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text_height/"
description: "text_height – Returns the height of a font in pixels. Allegro game programming library."
---

<p>text_height – Returns the height of a font in pixels. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int text_height(const FONT *f)</code></pre><h2>DESCRIPTION</h2>
<p>Returns the height (in pixels) of the specified font. Example:</p>

<pre>   int height = text_height(font);
   ...
   bmp = create_bitmap(width, height);</pre>
 <h2>SEE ALSO</h2>
<p><b>text_length</b>(3alleg4), <b>ex12bit</b>(3alleg4), <b>exmidi</b>(3alleg4), <b>expackf</b>(3alleg4), <b>expat</b>(3alleg4), <b>exsprite</b>(3alleg4), <b>exsyscur</b>(3alleg4), <b>exunicod</b>(3alleg4)</p>

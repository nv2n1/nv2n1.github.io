---
title: "text_length(3)"
name: "text_length"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text_length/"
description: "text_length – Returns the length of a string in pixels. Allegro game programming library."
---

<p>text_length – Returns the length of a string in pixels. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int text_length(const FONT *f, const char *str);</code></pre><h2>DESCRIPTION</h2>
<p>Returns the length (in pixels) of a string in the specified font. Example:</p>

<pre>   int width = text_length(font, &quot;I love spam&quot;);
   ...
   bmp = create_bitmap(width, height);</pre>
 <h2>SEE ALSO</h2>
<p><b>text_height</b>(3alleg4), <b>ex12bit</b>(3alleg4), <b>exmidi</b>(3alleg4), <b>expat</b>(3alleg4), <b>exunicod</b>(3alleg4)</p>

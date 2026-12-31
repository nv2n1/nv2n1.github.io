---
title: "transpose_font(3)"
name: "transpose_font"
section: "3"
letter: "t"
url: "/docs/linux/man/3-transpose_font/"
description: "transpose_font – Transposes all characters in a font. Allegro game programming library."
---

<p>transpose_font – Transposes all characters in a font. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int transpose_font(FONT *f, int drange)</code></pre><h2>DESCRIPTION</h2>
<p>This function transposes all characters in a font, effectively remapping the font. Example:</p>

<pre>   FONT *myfont;
   FONT *capitals;
   ...
   /* Create a font of only capital letters */
   capitals = extract_font_range(myfont, 'A', 'Z');
   
   /* Now transpose the characters in the font so that they will be used */
   /*  for the lower case letters a-z */
   transpose_font(capitals, 'a'-'A');
   textout_ex(screen, capitals, &quot;allcaps&quot;,
              100, 100, makecol(255,255,255), 0);</pre> <h2>RETURN VALUE</h2>
<p>Returns 0 on success, -1 on failure.</p>
 <h2>SEE ALSO</h2>
<p><b>get_font_range_begin</b>(3alleg4), <b>get_font_range_end</b>(3alleg4), <b>merge_fonts</b>(3alleg4), <b>extract_font_range</b>(3alleg4)</p>

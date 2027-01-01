---
title: "font_has_alpha(3)"
name: "font_has_alpha"
section: "3"
letter: "f"
url: "/docs/linux/man/3-font_has_alpha/"
description: "font_has_alpha – Search all pixels of a font for alpha values. Allegro game programming library."
---

<p>font_has_alpha – Search all pixels of a font for alpha values. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int font_has_alpha(FONT *f)</code></pre><h2>DESCRIPTION</h2>
<p>This function goes through all pixels of all glyphs in the font and looks for alpha values.</p> <h2>RETURN VALUE</h2>
<p>Returns TRUE if any alpha pixels are found, else FALSE.</p>
 <h2>SEE ALSO</h2>
<p><b>is_trans_font</b>(3alleg4)</p>

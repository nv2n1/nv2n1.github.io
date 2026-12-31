---

title: "is_trans_font(3)"
name: "is_trans_font"
section: "3"
letter: "i"
url: "/docs/linux/man/3-is_trans_font/"
description: "is_trans_font – Returns TRUE if a font uses transparency. Allegro game programming library."
---

<p>is_trans_font – Returns TRUE if a font uses transparency. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int is_trans_font(FONT *f)</code></pre><h2>DESCRIPTION</h2>
<p>This function checks if the given font is a color font using draw_trans_sprite to render glyphs.</p> <h2>RETURN VALUE</h2>
<p>Returns TRUE if the font uses transparency, FALSE if it does not.</p>
 <h2>SEE ALSO</h2>
<p><b>make_trans_font</b>(3alleg4), <b>is_color_font</b>(3alleg4), <b>is_mono_font</b>(3alleg4)</p>

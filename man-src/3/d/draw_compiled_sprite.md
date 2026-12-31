---

title: "draw_compiled_sprite(3)"
name: "draw_compiled_sprite"
section: "3"
letter: "d"
url: "/docs/linux/man/3-draw_compiled_sprite/"
description: "draw_compiled_sprite – Draws a compiled sprite. Allegro game programming library."
---

<p>draw_compiled_sprite – Draws a compiled sprite. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void draw_compiled_sprite(BITMAP *bmp, const COMPILED_SPRITE *sprite, int x, int y);</code></pre><h2>DESCRIPTION</h2>
<p>Draws a compiled sprite onto a bitmap at the specified position. The sprite must have been compiled for the correct type of bitmap (linear or planar). This function does not support clipping.</p>
<p>Hint: if not being able to clip compiled sprites is a problem, a neat trick is to set up a work surface (memory bitmap, mode-X virtual screen, or whatever) a bit bigger than you really need, and use the middle of it as your screen. That way you can draw slightly off the edge without any trouble...</p>

 <h2>SEE ALSO</h2>
<p><b>get_compiled_sprite</b>(3alleg4), <b>draw_sprite</b>(3alleg4), <b>draw_rle_sprite</b>(3alleg4), <b>bitmap_mask_color</b>(3alleg4)</p>

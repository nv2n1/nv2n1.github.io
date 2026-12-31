---

title: "draw_rle_sprite(3)"
name: "draw_rle_sprite"
section: "3"
letter: "d"
url: "/docs/linux/man/3-draw_rle_sprite/"
description: "draw_rle_sprite – Draws an RLE sprite. Allegro game programming library."
---

<p>draw_rle_sprite – Draws an RLE sprite. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void draw_rle_sprite(BITMAP *bmp, const RLE_SPRITE *sprite, int x, int y);</code></pre><h2>DESCRIPTION</h2>
<p>Draws an RLE sprite onto a bitmap at the specified position. Example:</p>

<pre>   RLE_SPRITE *rle_sprite;
   ...
   draw_rle_sprite(screen, rle_sprite, 100, 100);</pre>
 <h2>SEE ALSO</h2>
<p><b>get_rle_sprite</b>(3alleg4), <b>draw_sprite</b>(3alleg4), <b>draw_compiled_sprite</b>(3alleg4), <b>draw_trans_rle_sprite</b>(3alleg4), <b>draw_lit_rle_sprite</b>(3alleg4), <b>bitmap_mask_color</b>(3alleg4)</p>

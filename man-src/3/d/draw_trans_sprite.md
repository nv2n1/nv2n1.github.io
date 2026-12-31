---

title: "draw_trans_sprite(3)"
name: "draw_trans_sprite"
section: "3"
letter: "d"
url: "/docs/linux/man/3-draw_trans_sprite/"
description: "draw_trans_sprite – Draws a sprite blending it with the destination. Allegro game programming library."
---

<p>draw_trans_sprite – Draws a sprite blending it with the destination. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void draw_trans_sprite(BITMAP *bmp, BITMAP *sprite, int x, int y);</code></pre><h2>DESCRIPTION</h2>
<p>Uses the global color_map table or truecolor blender functions to overlay the sprite on top of the existing image. This must only be used after you have set up the color mapping table (for 256-color modes) or blender functions (for truecolor modes). Because it involves reading as well as writing the bitmap memory, translucent drawing is very slow if you draw directly to video RAM, so wherever possible you should use a memory bitmap instead. Example:</p>

<pre>   /* Some one time initialisation code. */
   COLOR_MAP global_trans_table;
   create_trans_table(&amp;global_trans_table, my_palette,
                      128, 128, 128, NULL);
   ...
   if (get_color_depth() == 8)
      color_map = &amp;global_trans_table;
   else
      set_trans_blender(128, 128, 128, 128);
   
   draw_trans_sprite(buffer, ghost_sprite, x, y);</pre>
<p>The bitmap and sprite must normally be in the same color depth, but as a special case you can draw 32 bit RGBA format sprites onto any hicolor or truecolor bitmap, as long as you call set_alpha_blender() first, and you can draw 8-bit alpha images onto a 32-bit RGBA destination, as long as you call set_write_alpha_blender() first. As draw_sprite() this function skips transparent pixels, except if the source sprite is an 8-bit image; if this is the case, you should pay attention to properly set up your color map table for index 0.</p>
 <h2>SEE ALSO</h2>
<p><b>draw_sprite</b>(3alleg4), <b>draw_lit_sprite</b>(3alleg4), <b>draw_trans_rle_sprite</b>(3alleg4), <b>color_map</b>(3alleg4), <b>set_trans_blender</b>(3alleg4), <b>set_alpha_blender</b>(3alleg4), <b>set_write_alpha_blender</b>(3alleg4), <b>bitmap_mask_color</b>(3alleg4), <b>exalpha</b>(3alleg4), <b>exblend</b>(3alleg4), <b>exlights</b>(3alleg4), <b>exrotscl</b>(3alleg4), <b>extrans</b>(3alleg4), <b>exxfade</b>(3alleg4)</p>

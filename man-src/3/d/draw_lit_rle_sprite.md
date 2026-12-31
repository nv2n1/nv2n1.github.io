---

title: "draw_lit_rle_sprite(3)"
name: "draw_lit_rle_sprite"
section: "3"
letter: "d"
url: "/docs/linux/man/3-draw_lit_rle_sprite/"
description: "draw_lit_rle_sprite – Draws a tinted RLE sprite. Allegro game programming library."
---

<p>draw_lit_rle_sprite – Draws a tinted RLE sprite. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void draw_lit_rle_sprite(BITMAP *bmp, const RLE_SPRITE *sprite, int x, y, color);</code></pre><h2>DESCRIPTION</h2>
<p>Tinted version of draw_rle_sprite(). See the description of draw_lit_sprite(). This must only be used after you have set up the color mapping table (for 256-color modes) or blender functions (for truecolor modes). Example:</p>

<pre>   /* Some one time initialisation code. */
   COLOR_MAP global_light_table;
   create_light_table(&amp;global_trans_table, my_palette,
                      10, 10, 60, NULL);
   ...
   if (get_color_depth() == 8)
      color_map = &amp;global_light_table;
   else
      set_trans_blender(40, 40, 255, 255);
   
   /* Lit the cape with a blueish light. */
   draw_lit_rle_sprite(buffer, rle_colored_cape, x, y, 64);</pre>

 <h2>SEE ALSO</h2>
<p><b>draw_rle_sprite</b>(3alleg4), <b>draw_trans_rle_sprite</b>(3alleg4), <b>draw_lit_sprite</b>(3alleg4), <b>color_map</b>(3alleg4), <b>set_trans_blender</b>(3alleg4), <b>bitmap_mask_color</b>(3alleg4)</p>

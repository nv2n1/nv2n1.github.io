---

title: "draw_gouraud_sprite(3)"
name: "draw_gouraud_sprite"
section: "3"
letter: "d"
url: "/docs/linux/man/3-draw_gouraud_sprite/"
description: "draw_gouraud_sprite – Draws a sprite with gouraud shading. Allegro game programming library."
---

<p>draw_gouraud_sprite – Draws a sprite with gouraud shading. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void draw_gouraud_sprite(BITMAP *bmp, BITMAP *sprite, int x, int y, int c1, int c2, int c3, int c4);</code></pre><h2>DESCRIPTION</h2>
<p>More sophisticated version of draw_lit_sprite(): the `color' parameter is not constant across the sprite image anymore but interpolated between the four specified corner colors. The corner values passed to this function indicate the strength of the color applied on them, ranging from 0 (no strength) to 255 (full strength). Example:</p>

<pre>   /* Some one time initialisation code. */
   COLOR_MAP global_light_table;
   create_light_table(&amp;global_trans_table, my_palette,
                      0, 0, 0, NULL);
   ...
   if (get_color_depth() == 8)
      color_map = &amp;global_light_table;
   else
      set_trans_blender(0, 0, 0, 128);
   
   /* Enemies are in shadow unless lit by torch. */
   draw_gouraud_sprite(buffer, menacing_spy, x, y,
                       light_strength_on_corner_1,
                       light_strength_on_corner_2,
                       light_strength_on_corner_3,
                       light_strength_on_corner_4);</pre>
 <h2>SEE ALSO</h2>
<p><b>draw_sprite</b>(3alleg4), <b>draw_lit_sprite</b>(3alleg4), <b>color_map</b>(3alleg4), <b>set_trans_blender</b>(3alleg4), <b>bitmap_mask_color</b>(3alleg4), <b>exshade</b>(3alleg4)</p>

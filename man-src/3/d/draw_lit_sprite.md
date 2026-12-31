---

title: "draw_lit_sprite(3)"
name: "draw_lit_sprite"
section: "3"
letter: "d"
url: "/docs/linux/man/3-draw_lit_sprite/"
description: "draw_lit_sprite – Draws a sprite tinted with a specific color. Allegro game programming library."
---

<p>draw_lit_sprite – Draws a sprite tinted with a specific color. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void draw_lit_sprite(BITMAP *bmp, BITMAP *sprite, int x, int y, int color);</code></pre><h2>DESCRIPTION</h2>
<p>In 256-color modes, uses the global color_map table to tint the sprite image to the specified color or to light it to the level specified by `color', depending on the function which was used to build the table (create_trans_table or create_light_table), and draws the resulting image to the destination bitmap. In truecolor modes, uses the blender functions to light the sprite image using the alpha level specified by `color' (the alpha level which was passed to the blender functions is ignored) and draws the resulting image to the destination bitmap. The `color' parameter must be in the range [0-255] whatever its actual meaning is. This must only be used after you have set up the color mapping table (for 256-color modes) or blender functions (for truecolor modes). Example:</p>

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
   draw_lit_sprite(buffer, colored_cape, x, y, 64);</pre>
 <h2>SEE ALSO</h2>
<p><b>draw_sprite</b>(3alleg4), <b>draw_trans_sprite</b>(3alleg4), <b>draw_gouraud_sprite</b>(3alleg4), <b>draw_lit_rle_sprite</b>(3alleg4), <b>color_map</b>(3alleg4), <b>set_trans_blender</b>(3alleg4), <b>bitmap_mask_color</b>(3alleg4), <b>exblend</b>(3alleg4)</p>

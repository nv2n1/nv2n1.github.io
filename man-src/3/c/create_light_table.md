---

title: "create_light_table(3)"
name: "create_light_table"
section: "3"
letter: "c"
url: "/docs/linux/man/3-create_light_table/"
description: "create_light_table – Fills a color mapping table for lighting effects. Allegro game programming library."
---

<p>create_light_table – Fills a color mapping table for lighting effects. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void create_light_table(COLOR_MAP *table, const PALETTE pal, int r, g, b, void (*callback)(int pos));</code></pre><h2>DESCRIPTION</h2>
<p>Fills the specified color mapping table with lookup data for doing lighting effects with the specified palette. When combining the colors c1 and c2 with this table, c1 is treated as a light level from 0-255. At light level 255 the table will output color c2 unchanged, at light level 0 it will output the r, g, b value you specify to this function, and at intermediate light levels it will output a color somewhere between the two extremes. The r, g, and b values are in the range 0-63.</p>
<p>This function will take advantage of the global rgb_ap variable to speed up color conversions. If the callback function is not NULL, it will be called 256 times during the calculation, allowing you to display a progress indicator. Example:</p>

<pre>   COLOR_MAP light_table;
   ...
   /* Build a color lookup table for lighting effects. */
   create_light_table(&amp;light_table, pal, 0, 0, 0, NULL);</pre>
 <h2>SEE ALSO</h2>
<p><b>color_map</b>(3alleg4), <b>create_trans_table</b>(3alleg4), <b>create_color_table</b>(3alleg4), <b>create_blender_table</b>(3alleg4), <b>draw_trans_sprite</b>(3alleg4), <b>draw_lit_sprite</b>(3alleg4), <b>draw_gouraud_sprite</b>(3alleg4), <b>rgb_map</b>(3alleg4), <b>ex3d</b>(3alleg4), <b>exshade</b>(3alleg4), <b>extrans</b>(3alleg4)</p>

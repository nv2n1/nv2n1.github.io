---

title: "create_blender_table(3)"
name: "create_blender_table"
section: "3"
letter: "c"
url: "/docs/linux/man/3-create_blender_table/"
description: "create_blender_table – Emulates truecolor blender effects in paletted modes. Allegro game programming library."
---

<p>create_blender_table – Emulates truecolor blender effects in paletted modes. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void create_blender_table(COLOR_MAP *table, const PALETTE pal, void (*callback)(int pos));</code></pre><h2>DESCRIPTION</h2>
<p>Fills the specified color mapping table with lookup data for doing a paletted equivalent of whatever truecolor blender mode is currently selected. After calling set_trans_blender(), set_blender_mode(), or any of the other truecolor blender mode routines, you can use this function to create an 8-bit mapping table that will have the same results as whatever 24-bit blending mode you have enabled.</p>
 <h2>SEE ALSO</h2>
<p><b>color_map</b>(3alleg4), <b>create_light_table</b>(3alleg4), <b>create_trans_table</b>(3alleg4), <b>create_color_table</b>(3alleg4), <b>draw_trans_sprite</b>(3alleg4), <b>draw_lit_sprite</b>(3alleg4), <b>draw_gouraud_sprite</b>(3alleg4), <b>set_trans_blender</b>(3alleg4), <b>set_blender_mode</b>(3alleg4)</p>

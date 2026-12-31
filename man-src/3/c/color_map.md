---

title: "color_map(3)"
name: "color_map"
section: "3"
letter: "c"
url: "/docs/linux/man/3-color_map/"
description: "color_map – Global pointer to the color mapping table. Allegro game programming library."
---

<p>color_map – Global pointer to the color mapping table. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
extern COLOR_MAP *color_map;</code></pre><h2>DESCRIPTION</h2>
<p>Global pointer to the color mapping table. You must allocate your own COLOR_MAP either statically or dynamically and set color_map to it before using any translucent or lit drawing functions in a 256-color video mode! Example:</p>

<pre>   color_map = malloc(sizeof(COLOR_MAP));
   if (!color_map)
      abort_on_error(&quot;Not enough memory for color map!&quot;);</pre>
 <h2>SEE ALSO</h2>
<p><b>create_color_table</b>(3alleg4), <b>create_light_table</b>(3alleg4), <b>create_trans_table</b>(3alleg4), <b>create_blender_table</b>(3alleg4), <b>set_trans_blender</b>(3alleg4), <b>draw_trans_sprite</b>(3alleg4), <b>draw_lit_sprite</b>(3alleg4), <b>draw_gouraud_sprite</b>(3alleg4), <b>drawing_mode</b>(3alleg4), <b>ex3d</b>(3alleg4), <b>excolmap</b>(3alleg4), <b>exlights</b>(3alleg4), <b>exshade</b>(3alleg4), <b>extrans</b>(3alleg4)</p>

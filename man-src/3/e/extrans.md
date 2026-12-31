---

title: "extrans(3)"
name: "extrans"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extrans/"
description: "extrans – Lighting and translucency effects. Allegro game programming library."
---

<p>extrans – Lighting and translucency effects. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;</code></pre><p>Example extrans</p><h2>DESCRIPTION</h2>
<p>This program demonstrates how to use the lighting and translucency functions. The first part of the example will show a dark screen illuminated by a spotlight you can move with your mouse. After a key press the example shows the full bitmap and the spotlight changes to be a reduced version of the background with 50% of translucency.</p>
<p>The translucency effect is easy to do in all color depths. However, the lighting effect has to be performed in a different way depending on whether the screen is in 8bit mode or another color depth. This is because additive drawing mode uses a different set of routines for truecolor modes.</p>
 <h2>SEE ALSO</h2>
<p><b>BITMAP</b>(3alleg4), <b>COLOR_MAP</b>(3alleg4), <b>END_OF_MAIN</b>(3alleg4), <b>PALETTE</b>(3alleg4), <b>RGB</b>(3alleg4), <b>RGB_MAP</b>(3alleg4), <b>SCREEN_H</b>(3alleg4), <b>SCREEN_W</b>(3alleg4), <b>allegro_error</b>(3alleg4), <b>allegro_init</b>(3alleg4), <b>allegro_message</b>(3alleg4), <b>bitmap_color_depth</b>(3alleg4), <b>blit</b>(3alleg4), <b>circlefill</b>(3alleg4), <b>clear_bitmap</b>(3alleg4), <b>clear_keybuf</b>(3alleg4), <b>color_map</b>(3alleg4), <b>create_bitmap</b>(3alleg4), <b>create_bitmap_ex</b>(3alleg4), <b>create_light_table</b>(3alleg4), <b>create_rgb_table</b>(3alleg4), <b>create_trans_table</b>(3alleg4), <b>destroy_bitmap</b>(3alleg4), <b>draw_trans_sprite</b>(3alleg4), <b>drawing_mode</b>(3alleg4), <b>install_keyboard</b>(3alleg4), <b>install_mouse</b>(3alleg4), <b>install_timer</b>(3alleg4), <b>keypressed</b>(3alleg4), <b>load_bitmap</b>(3alleg4), <b>mouse_x</b>(3alleg4), <b>mouse_y</b>(3alleg4), <b>poll_mouse</b>(3alleg4), <b>rectfill</b>(3alleg4), <b>replace_filename</b>(3alleg4), <b>rest</b>(3alleg4), <b>rgb_map</b>(3alleg4), <b>screen</b>(3alleg4), <b>set_alpha_blender</b>(3alleg4), <b>set_gfx_mode</b>(3alleg4), <b>set_palette</b>(3alleg4), <b>set_trans_blender</b>(3alleg4), <b>set_write_alpha_blender</b>(3alleg4), <b>stretch_blit</b>(3alleg4)</p>

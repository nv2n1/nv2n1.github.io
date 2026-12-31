---

title: "ex3d(3)"
name: "ex3d"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ex3d/"
description: "ex3d – 3d 'bouncy cubes' demo. Allegro game programming library."
---

<p>ex3d – 3d 'bouncy cubes' demo. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;</code></pre><p>Example ex3d</p><h2>DESCRIPTION</h2>
<p>This program demonstrates how to use the 3d matrix functions. It isn't a very elegant or efficient piece of code, but it does show the stuff in action. It is left to the reader as an exercise to design a proper model structure and rendering pipeline: after all, the best way to do that sort of stuff varies hugely from one game to another.</p>
<p>The example first shows a screen resolution selection dialog. Then, a number of bouncing 3d cubes are animated. Pressing a key modifies the rendering of the cubes, which can be wireframe, the more complex transparent perspective correct texture mapped version, and many other.</p>
 <h2>SEE ALSO</h2>
<p><b>BITMAP</b>(3alleg4), <b>COLOR_MAP</b>(3alleg4), <b>END_OF_MAIN</b>(3alleg4), <b>MATRIX</b>(3alleg4), <b>PALETTE</b>(3alleg4), <b>POLYTYPE_ATEX</b>(3alleg4), <b>POLYTYPE_ATEX_LIT</b>(3alleg4), <b>POLYTYPE_ATEX_MASK</b>(3alleg4), <b>POLYTYPE_ATEX_MASK_LIT</b>(3alleg4), <b>POLYTYPE_ATEX_MASK_TRANS</b>(3alleg4), <b>POLYTYPE_ATEX_TRANS</b>(3alleg4), <b>POLYTYPE_FLAT</b>(3alleg4), <b>POLYTYPE_GCOL</b>(3alleg4), <b>POLYTYPE_GRGB</b>(3alleg4), <b>POLYTYPE_PTEX</b>(3alleg4), <b>POLYTYPE_PTEX_LIT</b>(3alleg4), <b>POLYTYPE_PTEX_MASK</b>(3alleg4), <b>POLYTYPE_PTEX_MASK_LIT</b>(3alleg4), <b>POLYTYPE_PTEX_MASK_TRANS</b>(3alleg4), <b>POLYTYPE_PTEX_TRANS</b>(3alleg4), <b>RGB</b>(3alleg4), <b>RGB_MAP</b>(3alleg4), <b>SCREEN_H</b>(3alleg4), <b>SCREEN_W</b>(3alleg4), <b>V3D</b>(3alleg4), <b>allegro_error</b>(3alleg4), <b>allegro_exit</b>(3alleg4), <b>allegro_init</b>(3alleg4), <b>allegro_message</b>(3alleg4), <b>apply_matrix</b>(3alleg4), <b>bitmap_color_depth</b>(3alleg4), <b>bitmap_mask_color</b>(3alleg4), <b>blit</b>(3alleg4), <b>clear_bitmap</b>(3alleg4), <b>clear_to_color</b>(3alleg4), <b>color_map</b>(3alleg4), <b>create_bitmap</b>(3alleg4), <b>create_light_table</b>(3alleg4), <b>create_rgb_table</b>(3alleg4), <b>create_trans_table</b>(3alleg4), <b>desktop_palette</b>(3alleg4), <b>destroy_bitmap</b>(3alleg4), <b>fixed</b>(3alleg4), <b>fixtoi</b>(3alleg4), <b>font</b>(3alleg4), <b>get_transformation_matrix</b>(3alleg4), <b>gfx_mode_select_ex</b>(3alleg4), <b>install_keyboard</b>(3alleg4), <b>install_mouse</b>(3alleg4), <b>install_timer</b>(3alleg4), <b>itofix</b>(3alleg4), <b>key</b>(3alleg4), <b>keypressed</b>(3alleg4), <b>line</b>(3alleg4), <b>palette_color</b>(3alleg4), <b>persp_project</b>(3alleg4), <b>polygon_z_normal</b>(3alleg4), <b>quad3d</b>(3alleg4), <b>readkey</b>(3alleg4), <b>rect</b>(3alleg4), <b>retrace_count</b>(3alleg4), <b>rgb_map</b>(3alleg4), <b>screen</b>(3alleg4), <b>set_color_depth</b>(3alleg4), <b>set_gfx_mode</b>(3alleg4), <b>set_palette</b>(3alleg4), <b>set_projection_viewport</b>(3alleg4), <b>set_trans_blender</b>(3alleg4), <b>textout_ex</b>(3alleg4), <b>textprintf_ex</b>(3alleg4), <b>vsync</b>(3alleg4)</p>

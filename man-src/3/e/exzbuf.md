---

title: "exzbuf(3)"
name: "exzbuf"
section: "3"
letter: "e"
url: "/docs/linux/man/3-exzbuf/"
description: "exzbuf – Z-buffered polygons demo. Allegro game programming library."
---

<p>exzbuf – Z-buffered polygons demo. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;</code></pre><p>Example exzbuf</p><h2>DESCRIPTION</h2>
<p>This program demonstrates how to use Z-buffered polygons and floating point 3D math routines. It also provides a simple way to compute fps (frames per second) using a timer. After selecting a screen resolution through the standard GUI dialog, the example shows two 3D cubes rotating and intersecting each other. Rather than having full polygons incorrectly overlap other polygons due to per-polygon sorting, each pixel is drawn at the correct depth.</p>
 <h2>SEE ALSO</h2>
<p><b>BITMAP</b>(3alleg4), <b>END_OF_FUNCTION</b>(3alleg4), <b>END_OF_MAIN</b>(3alleg4), <b>LOCK_FUNCTION</b>(3alleg4), <b>LOCK_VARIABLE</b>(3alleg4), <b>MATRIX_f</b>(3alleg4), <b>PALETTE</b>(3alleg4), <b>POLYTYPE_GCOL</b>(3alleg4), <b>SCREEN_H</b>(3alleg4), <b>SCREEN_W</b>(3alleg4), <b>V3D_f</b>(3alleg4), <b>ZBUFFER</b>(3alleg4), <b>allegro_error</b>(3alleg4), <b>allegro_exit</b>(3alleg4), <b>allegro_init</b>(3alleg4), <b>allegro_message</b>(3alleg4), <b>apply_matrix_f</b>(3alleg4), <b>bitmap_color_depth</b>(3alleg4), <b>blit</b>(3alleg4), <b>clear_bitmap</b>(3alleg4), <b>clear_zbuffer</b>(3alleg4), <b>create_bitmap</b>(3alleg4), <b>create_zbuffer</b>(3alleg4), <b>desktop_palette</b>(3alleg4), <b>destroy_bitmap</b>(3alleg4), <b>destroy_zbuffer</b>(3alleg4), <b>font</b>(3alleg4), <b>get_transformation_matrix_f</b>(3alleg4), <b>gfx_mode_select_ex</b>(3alleg4), <b>install_int</b>(3alleg4), <b>install_keyboard</b>(3alleg4), <b>install_mouse</b>(3alleg4), <b>install_timer</b>(3alleg4), <b>keypressed</b>(3alleg4), <b>palette_color</b>(3alleg4), <b>persp_project_f</b>(3alleg4), <b>polygon_z_normal_f</b>(3alleg4), <b>quad3d_f</b>(3alleg4), <b>readkey</b>(3alleg4), <b>screen</b>(3alleg4), <b>set_color_depth</b>(3alleg4), <b>set_gfx_mode</b>(3alleg4), <b>set_palette</b>(3alleg4), <b>set_palette_range</b>(3alleg4), <b>set_projection_viewport</b>(3alleg4), <b>set_zbuffer</b>(3alleg4), <b>textprintf_ex</b>(3alleg4), <b>vsync</b>(3alleg4)</p>

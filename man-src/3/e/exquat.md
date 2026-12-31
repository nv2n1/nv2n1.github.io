---

title: "exquat(3)"
name: "exquat"
section: "3"
letter: "e"
url: "/docs/linux/man/3-exquat/"
description: "exquat – A comparison between Euler angles and quaternions. Allegro game programming library."
---

<p>exquat – A comparison between Euler angles and quaternions. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;</code></pre><p>Example exquat</p><h2>DESCRIPTION</h2>
<p>Euler angles are convenient for storing and creating 3D orientations. However, this program demonstrates that they are not good when interpolating between two different orientations. The problem is solved by using Allegro's quaternion operations.</p>
<p>In this program, two cubes are rotated between random orientations. Notice that although they have the same beginning and ending orientations, they do not follow the same path between orientations.</p>
<p>One cube is being rotated by directly incrementing or decrementing the Euler angles from the starting point to the ending point. This is an intuitive notion, but it is incorrect because it does not cause the object to turn around a single unchanging axis of rotation. The axis of rotation wobbles resulting in the object spinning in strange ways. The object will eventually end up in the orientation that the user intended, but it gets there in a way that is unattractive. Imagine if this method was used to update the position of a camera in a game! Sometimes it would swing wildly and disorient the player.</p>
<p>The other cube is animated using quaternions. This results in a much more pleasing animation because the cube turns around a single axis of rotation.</p>
 <h2>SEE ALSO</h2>
<p><b>BITMAP</b>(3alleg4), <b>END_OF_MAIN</b>(3alleg4), <b>MATRIX_f</b>(3alleg4), <b>QUAT</b>(3alleg4), <b>acquire_bitmap</b>(3alleg4), <b>allegro_error</b>(3alleg4), <b>allegro_init</b>(3alleg4), <b>allegro_message</b>(3alleg4), <b>apply_matrix_f</b>(3alleg4), <b>blit</b>(3alleg4), <b>circle</b>(3alleg4), <b>clear_keybuf</b>(3alleg4), <b>clear_to_color</b>(3alleg4), <b>create_bitmap</b>(3alleg4), <b>desktop_palette</b>(3alleg4), <b>destroy_bitmap</b>(3alleg4), <b>font</b>(3alleg4), <b>get_camera_matrix_f</b>(3alleg4), <b>get_rotation_matrix</b>(3alleg4), <b>get_rotation_matrix_f</b>(3alleg4), <b>get_rotation_quat</b>(3alleg4), <b>install_keyboard</b>(3alleg4), <b>keypressed</b>(3alleg4), <b>line</b>(3alleg4), <b>matrix_mul_f</b>(3alleg4), <b>palette_color</b>(3alleg4), <b>persp_project_f</b>(3alleg4), <b>quat_interpolate</b>(3alleg4), <b>quat_to_matrix</b>(3alleg4), <b>readkey</b>(3alleg4), <b>release_bitmap</b>(3alleg4), <b>rest</b>(3alleg4), <b>screen</b>(3alleg4), <b>set_gfx_mode</b>(3alleg4), <b>set_palette</b>(3alleg4), <b>set_projection_viewport</b>(3alleg4), <b>textout_ex</b>(3alleg4)</p>

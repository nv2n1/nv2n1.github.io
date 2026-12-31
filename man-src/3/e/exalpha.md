---

title: "exalpha(3)"
name: "exalpha"
section: "3"
letter: "e"
url: "/docs/linux/man/3-exalpha/"
description: "exalpha – Creating and using 32 bit RGBA sprites. Allegro game programming library."
---

<p>exalpha – Creating and using 32 bit RGBA sprites. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;</code></pre><p>Example exalpha</p><h2>DESCRIPTION</h2>
<p>This program demonstrates how to use the 32 bit RGBA translucency functions to store an alpha channel along with a bitmap graphic. Two images are loaded from disk. One will be used for the background and the other as a sprite. The example generates an alpha channel for the sprite image, composing the 32 bit RGBA bitmap during runtime, and draws it at the position of the mouse cursor.</p>
 <h2>SEE ALSO</h2>
<p><b>BITMAP</b>(3alleg4), <b>END_OF_MAIN</b>(3alleg4), <b>SCREEN_H</b>(3alleg4), <b>SCREEN_W</b>(3alleg4), <b>allegro_error</b>(3alleg4), <b>allegro_init</b>(3alleg4), <b>allegro_message</b>(3alleg4), <b>blit</b>(3alleg4), <b>clear_keybuf</b>(3alleg4), <b>create_bitmap</b>(3alleg4), <b>destroy_bitmap</b>(3alleg4), <b>draw_trans_sprite</b>(3alleg4), <b>drawing_mode</b>(3alleg4), <b>font</b>(3alleg4), <b>getb</b>(3alleg4), <b>getg</b>(3alleg4), <b>getpixel</b>(3alleg4), <b>getr</b>(3alleg4), <b>install_keyboard</b>(3alleg4), <b>install_mouse</b>(3alleg4), <b>install_timer</b>(3alleg4), <b>keypressed</b>(3alleg4), <b>load_bitmap</b>(3alleg4), <b>makecol</b>(3alleg4), <b>mouse_x</b>(3alleg4), <b>mouse_y</b>(3alleg4), <b>putpixel</b>(3alleg4), <b>rectfill</b>(3alleg4), <b>replace_filename</b>(3alleg4), <b>screen</b>(3alleg4), <b>set_alpha_blender</b>(3alleg4), <b>set_color_conversion</b>(3alleg4), <b>set_color_depth</b>(3alleg4), <b>set_gfx_mode</b>(3alleg4), <b>set_multiply_blender</b>(3alleg4), <b>set_write_alpha_blender</b>(3alleg4), <b>solid_mode</b>(3alleg4), <b>stretch_blit</b>(3alleg4), <b>textprintf_ex</b>(3alleg4)</p>

---

title: "exmouse(3)"
name: "exmouse"
section: "3"
letter: "e"
url: "/docs/linux/man/3-exmouse/"
description: "exmouse – Getting input from the mouse. Allegro game programming library."
---

<p>exmouse – Getting input from the mouse. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;</code></pre><p>Example exmouse</p><h2>DESCRIPTION</h2>
<p>This program demonstrates how to get mouse input. The first part of the test retrieves the raw mouse input data and displays it on the screen without using any mouse cursor. When you press a key the standard arrow-like mouse cursor appears. You are not restricted to this shape, and a second key press modifies the cursor to be several concentric colored circles. They are not joined together, so you can still see bits of what's behind when you move the cursor over the printed text message.</p>
 <h2>SEE ALSO</h2>
<p><b>BITMAP</b>(3alleg4), <b>END_OF_MAIN</b>(3alleg4), <b>SCREEN_H</b>(3alleg4), <b>SCREEN_W</b>(3alleg4), <b>acquire_screen</b>(3alleg4), <b>allegro_error</b>(3alleg4), <b>allegro_init</b>(3alleg4), <b>allegro_message</b>(3alleg4), <b>bitmap_mask_color</b>(3alleg4), <b>circle</b>(3alleg4), <b>clear_keybuf</b>(3alleg4), <b>clear_to_color</b>(3alleg4), <b>create_bitmap</b>(3alleg4), <b>desktop_palette</b>(3alleg4), <b>destroy_bitmap</b>(3alleg4), <b>font</b>(3alleg4), <b>get_mouse_mickeys</b>(3alleg4), <b>install_keyboard</b>(3alleg4), <b>install_mouse</b>(3alleg4), <b>install_timer</b>(3alleg4), <b>key</b>(3alleg4), <b>keypressed</b>(3alleg4), <b>makecol</b>(3alleg4), <b>mouse_b</b>(3alleg4), <b>mouse_w</b>(3alleg4), <b>mouse_x</b>(3alleg4), <b>mouse_y</b>(3alleg4), <b>mouse_z</b>(3alleg4), <b>palette_color</b>(3alleg4), <b>poll_mouse</b>(3alleg4), <b>readkey</b>(3alleg4), <b>release_screen</b>(3alleg4), <b>screen</b>(3alleg4), <b>set_gfx_mode</b>(3alleg4), <b>set_mouse_sprite</b>(3alleg4), <b>set_mouse_sprite_focus</b>(3alleg4), <b>set_palette</b>(3alleg4), <b>show_mouse</b>(3alleg4), <b>textout_centre_ex</b>(3alleg4), <b>textout_ex</b>(3alleg4), <b>textprintf_centre_ex</b>(3alleg4), <b>textprintf_ex</b>(3alleg4), <b>textprintf_right_ex</b>(3alleg4), <b>vsync</b>(3alleg4)</p>

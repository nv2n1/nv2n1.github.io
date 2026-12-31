---

title: "exswitch(3)"
name: "exswitch"
section: "3"
letter: "e"
url: "/docs/linux/man/3-exswitch/"
description: "exswitch – Controlling the console switch mode for background running. Allegro game programming library."
---

<p>exswitch – Controlling the console switch mode for background running. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;</code></pre><p>Example exswitch</p><h2>DESCRIPTION</h2>
<p>This program shows how to control the console switching mode, and let your program run in the background. These functions don't apply to every platform and driver, for example you can't control the switching mode from a DOS program.</p>
<p>Yes, I know the fractal drawing is very slow: that's the point! This is so you can easily check whether it goes on working in the background after you switch away from the app.</p>
<p>Depending on the type of selected switching mode, you will see whether the contents of the screen are preserved or not.</p>
 <h2>SEE ALSO</h2>
<p><b>BITMAP</b>(3alleg4), <b>END_OF_FUNCTION</b>(3alleg4), <b>END_OF_MAIN</b>(3alleg4), <b>LOCK_FUNCTION</b>(3alleg4), <b>LOCK_VARIABLE</b>(3alleg4), <b>PALETTE</b>(3alleg4), <b>SCREEN_H</b>(3alleg4), <b>SCREEN_W</b>(3alleg4), <b>acquire_bitmap</b>(3alleg4), <b>acquire_screen</b>(3alleg4), <b>allegro_error</b>(3alleg4), <b>allegro_exit</b>(3alleg4), <b>allegro_init</b>(3alleg4), <b>allegro_message</b>(3alleg4), <b>bitmap_color_depth</b>(3alleg4), <b>blit</b>(3alleg4), <b>clear_to_color</b>(3alleg4), <b>create_sub_bitmap</b>(3alleg4), <b>desktop_palette</b>(3alleg4), <b>destroy_bitmap</b>(3alleg4), <b>font</b>(3alleg4), <b>get_display_switch_mode</b>(3alleg4), <b>gfx_mode_select_ex</b>(3alleg4), <b>install_int</b>(3alleg4), <b>install_keyboard</b>(3alleg4), <b>install_mouse</b>(3alleg4), <b>install_timer</b>(3alleg4), <b>keypressed</b>(3alleg4), <b>makecol</b>(3alleg4), <b>palette_color</b>(3alleg4), <b>putpixel</b>(3alleg4), <b>readkey</b>(3alleg4), <b>rectfill</b>(3alleg4), <b>release_bitmap</b>(3alleg4), <b>release_screen</b>(3alleg4), <b>screen</b>(3alleg4), <b>set_color_depth</b>(3alleg4), <b>set_display_switch_callback</b>(3alleg4), <b>set_display_switch_mode</b>(3alleg4), <b>set_gfx_mode</b>(3alleg4), <b>set_palette</b>(3alleg4), <b>textout_centre_ex</b>(3alleg4), <b>textprintf_centre_ex</b>(3alleg4)</p>

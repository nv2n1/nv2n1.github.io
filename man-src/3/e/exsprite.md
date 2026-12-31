---

title: "exsprite(3)"
name: "exsprite"
section: "3"
letter: "e"
url: "/docs/linux/man/3-exsprite/"
description: "exsprite – Datafiles access and sprite animation. Allegro game programming library."
---

<p>exsprite – Datafiles access and sprite animation. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;</code></pre><p>Example exsprite</p><h2>DESCRIPTION</h2>
<p>This example demonstrates how to use datafiles, various sprite drawing routines and flicker-free animation.</p>
<p>Why is the animate() routine coded in that way? As you probably know, VIDEO RAM is much slower than &quot;normal&quot; RAM, so it's advisable to reduce VRAM blits to a minimum. Drawing sprite on the screen (meaning in VRAM) and then clearing a background for it is not very fast. This example uses a different method which is much faster, but require a bit more memory.</p>
<p>First the buffer is cleared (it's a normal BITMAP), then the sprite is drawn on it, and when the drawing is finished this buffer is copied directly to the screen. So the end result is that there is a single VRAM blit instead of blitting/clearing the background and drawing a sprite on it. It's a good method even when you have to restore the background. And of course, it completely removes any flickering effect.</p>
<p>When one uses a big (ie. 800x600 background) and draws something on it, it's wise to use a copy of background somewhere in memory and restore background using this &quot;virtual background&quot;. When blitting from VRAM in SVGA modes, it's probably, that drawing routines have to switch banks on video card. I think, I don't have to remind how slow is it.</p>
<p>Note that on modern systems, the above isn't true anymore, and you usually get the best performance by caching all your animations in video ram and doing only VRAM-&gt;VRAM blits, so there is no more RAM-&gt;VRAM transfer at all anymore. And usually, such transfers can run in parallel on the graphics card's processor as well, costing virtually no main cpu time at all. See the exaccel example for an example of this.</p>
 <h2>SEE ALSO</h2>
<p><b>BITMAP</b>(3alleg4), <b>DATAFILE</b>(3alleg4), <b>END_OF_FUNCTION</b>(3alleg4), <b>END_OF_MAIN</b>(3alleg4), <b>LOCK_FUNCTION</b>(3alleg4), <b>LOCK_VARIABLE</b>(3alleg4), <b>SCREEN_H</b>(3alleg4), <b>SCREEN_W</b>(3alleg4), <b>allegro_error</b>(3alleg4), <b>allegro_init</b>(3alleg4), <b>allegro_message</b>(3alleg4), <b>blit</b>(3alleg4), <b>circle</b>(3alleg4), <b>clear_bitmap</b>(3alleg4), <b>clear_keybuf</b>(3alleg4), <b>create_bitmap</b>(3alleg4), <b>destroy_bitmap</b>(3alleg4), <b>draw_sprite</b>(3alleg4), <b>draw_sprite_h_flip</b>(3alleg4), <b>draw_sprite_v_flip</b>(3alleg4), <b>draw_sprite_vh_flip</b>(3alleg4), <b>fixed</b>(3alleg4), <b>font</b>(3alleg4), <b>hline</b>(3alleg4), <b>install_int_ex</b>(3alleg4), <b>install_keyboard</b>(3alleg4), <b>install_sound</b>(3alleg4), <b>install_timer</b>(3alleg4), <b>itofix</b>(3alleg4), <b>key</b>(3alleg4), <b>keypressed</b>(3alleg4), <b>load_datafile</b>(3alleg4), <b>makecol</b>(3alleg4), <b>palette_color</b>(3alleg4), <b>pivot_sprite</b>(3alleg4), <b>pivot_sprite_v_flip</b>(3alleg4), <b>play_sample</b>(3alleg4), <b>rectfill</b>(3alleg4), <b>replace_filename</b>(3alleg4), <b>rest</b>(3alleg4), <b>screen</b>(3alleg4), <b>set_gfx_mode</b>(3alleg4), <b>set_palette</b>(3alleg4), <b>text_height</b>(3alleg4), <b>textout_centre_ex</b>(3alleg4), <b>unload_datafile</b>(3alleg4), <b>vsync</b>(3alleg4)</p>

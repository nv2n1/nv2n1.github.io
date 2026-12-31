---

title: "exupdate(3)"
name: "exupdate"
section: "3"
letter: "e"
url: "/docs/linux/man/3-exupdate/"
description: "exupdate – Supporting different screen update methods in a single program. Allegro game programming library."
---

<p>exupdate – Supporting different screen update methods in a single program. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;</code></pre><p>Example exupdate</p><h2>DESCRIPTION</h2>
<p>This program demonstrates how to support double buffering, page flipping, and triple buffering as options within a single program, and how to make things run at a constant rate no matter what the speed of your computer. You have to use this example from the command line to specify as first parameter a number which represents the type of video update you want: 1 for double buffering with memory bitmaps, 2 for page flipping, 3 for triple buffering and 4 for double buffering with system bitmaps. After this, a dialog allows you to select a screen resolution and finally you will see a kaleidoscopic animation, along with a frames per second counter on the top left of the screen.</p>
 <h2>SEE ALSO</h2>
<p><b>BITMAP</b>(3alleg4), <b>END_OF_FUNCTION</b>(3alleg4), <b>END_OF_MAIN</b>(3alleg4), <b>LOCK_FUNCTION</b>(3alleg4), <b>LOCK_VARIABLE</b>(3alleg4), <b>PALETTE</b>(3alleg4), <b>SCREEN_H</b>(3alleg4), <b>SCREEN_W</b>(3alleg4), <b>acquire_bitmap</b>(3alleg4), <b>allegro_error</b>(3alleg4), <b>allegro_init</b>(3alleg4), <b>allegro_message</b>(3alleg4), <b>bitmap_color_depth</b>(3alleg4), <b>blit</b>(3alleg4), <b>clear_bitmap</b>(3alleg4), <b>create_bitmap</b>(3alleg4), <b>create_system_bitmap</b>(3alleg4), <b>create_video_bitmap</b>(3alleg4), <b>desktop_palette</b>(3alleg4), <b>destroy_bitmap</b>(3alleg4), <b>enable_triple_buffer</b>(3alleg4), <b>fixcos</b>(3alleg4), <b>fixed</b>(3alleg4), <b>fixmul</b>(3alleg4), <b>fixsin</b>(3alleg4), <b>fixtoi</b>(3alleg4), <b>font</b>(3alleg4), <b>ftofix</b>(3alleg4), <b>generate_332_palette</b>(3alleg4), <b>gfx_capabilities</b>(3alleg4), <b>gfx_mode_select_ex</b>(3alleg4), <b>install_int_ex</b>(3alleg4), <b>install_keyboard</b>(3alleg4), <b>install_mouse</b>(3alleg4), <b>install_timer</b>(3alleg4), <b>keypressed</b>(3alleg4), <b>line</b>(3alleg4), <b>makecol</b>(3alleg4), <b>poll_scroll</b>(3alleg4), <b>release_bitmap</b>(3alleg4), <b>request_video_bitmap</b>(3alleg4), <b>screen</b>(3alleg4), <b>set_color_depth</b>(3alleg4), <b>set_gfx_mode</b>(3alleg4), <b>set_palette</b>(3alleg4), <b>show_video_bitmap</b>(3alleg4), <b>textout_ex</b>(3alleg4), <b>textprintf_ex</b>(3alleg4), <b>triangle</b>(3alleg4), <b>vsync</b>(3alleg4), <b>xor_mode</b>(3alleg4)</p>

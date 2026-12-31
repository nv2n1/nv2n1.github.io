---

title: "exaccel(3)"
name: "exaccel"
section: "3"
letter: "e"
url: "/docs/linux/man/3-exaccel/"
description: "exaccel – Using offscreen video memory to store source graphics for VBE/AF. Allegro game programming library."
---

<p>exaccel – Using offscreen video memory to store source graphics for VBE/AF. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;</code></pre><p>Example exaccel</p><h2>DESCRIPTION</h2>
<p>This program demonstrates how to use an offscreen part of the video memory to store source graphics for a hardware accelerated graphics driver. The example loads the `mysha.pcx' file and then blits it several times on the screen. Depending on whether you have enough video memory and Allegro supports the hardware acceleration features of your card, your success running this example may be none at all, sluggish performance due to software emulation, or flicker free smooth hardware accelerated animation.</p>
 <h2>SEE ALSO</h2>
<p><b>BITMAP</b>(3alleg4), <b>END_OF_MAIN</b>(3alleg4), <b>PALETTE</b>(3alleg4), <b>SCREEN_H</b>(3alleg4), <b>SCREEN_W</b>(3alleg4), <b>acquire_bitmap</b>(3alleg4), <b>allegro_error</b>(3alleg4), <b>allegro_init</b>(3alleg4), <b>allegro_message</b>(3alleg4), <b>blit</b>(3alleg4), <b>clear_bitmap</b>(3alleg4), <b>create_video_bitmap</b>(3alleg4), <b>destroy_bitmap</b>(3alleg4), <b>font</b>(3alleg4), <b>gfx_capabilities</b>(3alleg4), <b>install_keyboard</b>(3alleg4), <b>install_timer</b>(3alleg4), <b>keypressed</b>(3alleg4), <b>load_bitmap</b>(3alleg4), <b>readkey</b>(3alleg4), <b>release_bitmap</b>(3alleg4), <b>replace_filename</b>(3alleg4), <b>screen</b>(3alleg4), <b>set_gfx_mode</b>(3alleg4), <b>set_palette</b>(3alleg4), <b>show_video_bitmap</b>(3alleg4), <b>textout_ex</b>(3alleg4), <b>textprintf_ex</b>(3alleg4)</p>

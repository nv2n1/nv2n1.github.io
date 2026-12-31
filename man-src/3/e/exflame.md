---

title: "exflame(3)"
name: "exflame"
section: "3"
letter: "e"
url: "/docs/linux/man/3-exflame/"
description: "exflame – How to write directly to video memory improving performance. Allegro game programming library."
---

<p>exflame – How to write directly to video memory improving performance. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;</code></pre><p>Example exflame</p><h2>DESCRIPTION</h2>
<p>This program demonstrates how to write directly to video memory. It implements a simple fire effect, first by calling getpixel() and putpixel(), then by accessing video memory directly a byte at a time, and finally using block memory copy operations.</p>
 <h2>SEE ALSO</h2>
<p><b>END_OF_MAIN</b>(3alleg4), <b>PALETTE</b>(3alleg4), <b>SCREEN_H</b>(3alleg4), <b>SCREEN_W</b>(3alleg4), <b>acquire_screen</b>(3alleg4), <b>allegro_error</b>(3alleg4), <b>allegro_init</b>(3alleg4), <b>allegro_message</b>(3alleg4), <b>bmp_read_line</b>(3alleg4), <b>bmp_unwrite_line</b>(3alleg4), <b>bmp_write_line</b>(3alleg4), <b>clear_keybuf</b>(3alleg4), <b>font</b>(3alleg4), <b>getpixel</b>(3alleg4), <b>install_keyboard</b>(3alleg4), <b>keypressed</b>(3alleg4), <b>line</b>(3alleg4), <b>makecol</b>(3alleg4), <b>putpixel</b>(3alleg4), <b>release_screen</b>(3alleg4), <b>rest</b>(3alleg4), <b>screen</b>(3alleg4), <b>set_gfx_mode</b>(3alleg4), <b>set_palette</b>(3alleg4), <b>textout_ex</b>(3alleg4)</p>

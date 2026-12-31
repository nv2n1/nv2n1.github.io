---

title: "expackf(3)"
name: "expackf"
section: "3"
letter: "e"
url: "/docs/linux/man/3-expackf/"
description: "expackf – Using custom PACKFILE vtables. Allegro game programming library."
---

<p>expackf – Using custom PACKFILE vtables. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;</code></pre><p>Example expackf</p><h2>DESCRIPTION</h2>
<p>This program demonstrates the use of the packfile functions, with some simple tests.</p>
<p>The first test uses the standard packfile functions to transfer a bitmap file into a block of memory, then reads the bitmap out of the block of memory, using a custom packfile vtable.</p>
<p>The second test reads in a bitmap with another custom packfile vtable, which uses libc's file stream functions.</p>
<p>The third test demonstrates seeking with a custom vtable.</p>
<p>The fourth test reads two bitmaps, and dumps them back into a single file, using a custom vtable again.</p>

<p>Tools</p> <h2>SEE ALSO</h2>
<p><b>ASSERT</b>(3alleg4), <b>BITMAP</b>(3alleg4), <b>END_OF_MAIN</b>(3alleg4), <b>PACKFILE</b>(3alleg4), <b>PACKFILE_VTABLE</b>(3alleg4), <b>SCREEN_H</b>(3alleg4), <b>SCREEN_W</b>(3alleg4), <b>alert</b>(3alleg4), <b>allegro_error</b>(3alleg4), <b>allegro_init</b>(3alleg4), <b>allegro_message</b>(3alleg4), <b>blit</b>(3alleg4), <b>clear_bitmap</b>(3alleg4), <b>destroy_bitmap</b>(3alleg4), <b>file_size_ex</b>(3alleg4), <b>font</b>(3alleg4), <b>install_keyboard</b>(3alleg4), <b>key</b>(3alleg4), <b>load_bmp_pf</b>(3alleg4), <b>load_pcx</b>(3alleg4), <b>load_pcx_pf</b>(3alleg4), <b>load_tga_pf</b>(3alleg4), <b>pack_fclose</b>(3alleg4), <b>pack_fopen</b>(3alleg4), <b>pack_fopen_vtable</b>(3alleg4), <b>pack_fread</b>(3alleg4), <b>pack_fseek</b>(3alleg4), <b>readkey</b>(3alleg4), <b>save_bmp_pf</b>(3alleg4), <b>save_tga_pf</b>(3alleg4), <b>screen</b>(3alleg4), <b>set_color_depth</b>(3alleg4), <b>set_gfx_mode</b>(3alleg4), <b>text_height</b>(3alleg4), <b>textprintf_centre_ex</b>(3alleg4), <b>textprintf_ex</b>(3alleg4)</p>

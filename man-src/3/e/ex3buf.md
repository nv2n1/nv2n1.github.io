---

title: "ex3buf(3)"
name: "ex3buf"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ex3buf/"
description: "ex3buf – Mode-X triple buffering and retrace interrupt simulation. Allegro game programming library."
---

<p>ex3buf – Mode-X triple buffering and retrace interrupt simulation. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;</code></pre><p>Example ex3buf</p><h2>DESCRIPTION</h2>
<p>This program demonstrates the use of triple buffering. Several triangles are displayed rotating and bouncing on the screen until you press a key. Note that on some platforms you can't get real hardware triple buffering. The Allegro code remains the same, but most likely the graphic driver will emulate it. Unfortunately, in these cases you can't expect the animation to be completely smooth and flicker free.</p>
 <h2>SEE ALSO</h2>
<p><b>BITMAP</b>(3alleg4), <b>END_OF_MAIN</b>(3alleg4), <b>SCREEN_H</b>(3alleg4), <b>SCREEN_W</b>(3alleg4), <b>acquire_bitmap</b>(3alleg4), <b>allegro_error</b>(3alleg4), <b>allegro_init</b>(3alleg4), <b>allegro_message</b>(3alleg4), <b>clear_bitmap</b>(3alleg4), <b>clear_keybuf</b>(3alleg4), <b>create_video_bitmap</b>(3alleg4), <b>desktop_palette</b>(3alleg4), <b>destroy_bitmap</b>(3alleg4), <b>enable_triple_buffer</b>(3alleg4), <b>fixcos</b>(3alleg4), <b>fixed</b>(3alleg4), <b>fixmul</b>(3alleg4), <b>fixsin</b>(3alleg4), <b>fixtoi</b>(3alleg4), <b>font</b>(3alleg4), <b>gfx_capabilities</b>(3alleg4), <b>install_keyboard</b>(3alleg4), <b>install_mouse</b>(3alleg4), <b>install_timer</b>(3alleg4), <b>itofix</b>(3alleg4), <b>keypressed</b>(3alleg4), <b>poll_scroll</b>(3alleg4), <b>release_bitmap</b>(3alleg4), <b>request_video_bitmap</b>(3alleg4), <b>screen</b>(3alleg4), <b>set_gfx_mode</b>(3alleg4), <b>set_palette</b>(3alleg4), <b>textout_ex</b>(3alleg4), <b>triangle</b>(3alleg4), <b>ustrzcpy</b>(3alleg4)</p>

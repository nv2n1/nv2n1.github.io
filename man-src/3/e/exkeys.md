---

title: "exkeys(3)"
name: "exkeys"
section: "3"
letter: "e"
url: "/docs/linux/man/3-exkeys/"
description: "exkeys – How to get input from the keyboard in different ways. Allegro game programming library."
---

<p>exkeys – How to get input from the keyboard in different ways. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;</code></pre><p>Example exkeys</p><h2>DESCRIPTION</h2>
<p>This program demonstrates how to access the keyboard. The first part shows the basic use of readkey(). The second part shows how to extract the ASCII value. Next come the scan codes. The fourth test detects modifier keys like alt or shift. The fifth test requires some focus to be passed. The final step shows how to use the global key array to read simultaneous key presses. The last method to detect key presses are keyboard callbacks. This is demonstrated by installing a keyboard callback, which marks all pressed keys by drawing to a grid.</p>
 <h2>SEE ALSO</h2>
<p><b>END_OF_FUNCTION</b>(3alleg4), <b>END_OF_MAIN</b>(3alleg4), <b>LOCK_FUNCTION</b>(3alleg4), <b>SCREEN_H</b>(3alleg4), <b>SCREEN_W</b>(3alleg4), <b>acquire_screen</b>(3alleg4), <b>allegro_error</b>(3alleg4), <b>allegro_init</b>(3alleg4), <b>allegro_message</b>(3alleg4), <b>blit</b>(3alleg4), <b>clear_keybuf</b>(3alleg4), <b>clear_to_color</b>(3alleg4), <b>desktop_palette</b>(3alleg4), <b>font</b>(3alleg4), <b>install_keyboard</b>(3alleg4), <b>install_timer</b>(3alleg4), <b>key</b>(3alleg4), <b>key_shifts</b>(3alleg4), <b>keyboard_lowlevel_callback</b>(3alleg4), <b>keypressed</b>(3alleg4), <b>makecol</b>(3alleg4), <b>readkey</b>(3alleg4), <b>rectfill</b>(3alleg4), <b>release_screen</b>(3alleg4), <b>rest</b>(3alleg4), <b>scancode_to_name</b>(3alleg4), <b>screen</b>(3alleg4), <b>set_gfx_mode</b>(3alleg4), <b>set_palette</b>(3alleg4), <b>textout_ex</b>(3alleg4), <b>textprintf_centre_ex</b>(3alleg4), <b>textprintf_ex</b>(3alleg4), <b>ureadkey</b>(3alleg4), <b>usprintf</b>(3alleg4), <b>ustrzncpy</b>(3alleg4)</p>

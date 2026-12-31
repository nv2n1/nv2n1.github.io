---

title: "extimer(3)"
name: "extimer"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extimer/"
description: "extimer – Using the timer (delays and interrupts). Allegro game programming library."
---

<p>extimer – Using the timer (delays and interrupts). Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;</code></pre><p>Example extimer</p><h2>DESCRIPTION</h2>
<p>This program demonstrates how to use the timer routines. These can be a bit of a pain, because you have to be sure you lock all the memory that is used inside your interrupt handlers. The first part of the example shows a basic use of timing using the blocking function rest(). The second part shows how to use three timers with different frequencies in a non blocking way.</p>
 <h2>SEE ALSO</h2>
<p><b>END_OF_FUNCTION</b>(3alleg4), <b>END_OF_MAIN</b>(3alleg4), <b>LOCK_FUNCTION</b>(3alleg4), <b>LOCK_VARIABLE</b>(3alleg4), <b>SCREEN_W</b>(3alleg4), <b>allegro_error</b>(3alleg4), <b>allegro_init</b>(3alleg4), <b>allegro_message</b>(3alleg4), <b>clear_to_color</b>(3alleg4), <b>desktop_palette</b>(3alleg4), <b>font</b>(3alleg4), <b>install_int</b>(3alleg4), <b>install_int_ex</b>(3alleg4), <b>install_keyboard</b>(3alleg4), <b>install_timer</b>(3alleg4), <b>key</b>(3alleg4), <b>keypressed</b>(3alleg4), <b>makecol</b>(3alleg4), <b>readkey</b>(3alleg4), <b>rest</b>(3alleg4), <b>screen</b>(3alleg4), <b>set_gfx_mode</b>(3alleg4), <b>set_palette</b>(3alleg4), <b>textprintf_centre_ex</b>(3alleg4)</p>

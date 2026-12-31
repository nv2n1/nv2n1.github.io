---

title: "key_led_flag(3)"
name: "key_led_flag"
section: "3"
letter: "k"
url: "/docs/linux/man/3-key_led_flag/"
description: "key_led_flag – Flag to prevent the keyboard LEDs from being updated. Allegro game programming library."
---

<p>key_led_flag – Flag to prevent the keyboard LEDs from being updated. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
extern int key_led_flag;</code></pre><h2>DESCRIPTION</h2>
<p>By default, the capslock, numlock, and scroll-lock keys toggle the keyboard LED indicators when they are pressed. If you are using these keys for input in your game (eg. capslock to fire) this may not be desirable, so you can clear this flag to prevent the LED's being updated.</p>

 <h2>SEE ALSO</h2>
<p><b>install_keyboard</b>(3alleg4), <b>set_leds</b>(3alleg4)</p>

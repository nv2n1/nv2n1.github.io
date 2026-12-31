---

title: "keypressed(3)"
name: "keypressed"
section: "3"
letter: "k"
url: "/docs/linux/man/3-keypressed/"
description: "keypressed – Tells if there are keypresses waiting in the input buffer. Allegro game programming library."
---

<p>keypressed – Tells if there are keypresses waiting in the input buffer. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int keypressed();</code></pre><h2>DESCRIPTION</h2>
<p>Returns TRUE if there are keypresses waiting in the input buffer. You can use this to see if the next call to readkey() is going to block or to simply wait for the user to press a key while you still update the screen possibly drawing some animation. Example:</p>

<pre>   while (!keypressed()) {
      /* Show cool animated logo. */
   }
   /* So he skipped our title screen. */</pre>
 <h2>SEE ALSO</h2>
<p><b>install_keyboard</b>(3alleg4), <b>readkey</b>(3alleg4), <b>ureadkey</b>(3alleg4), <b>clear_keybuf</b>(3alleg4), <b>simulate_keypress</b>(3alleg4), <b>simulate_ukeypress</b>(3alleg4)</p>

---

title: "clear_keybuf(3)"
name: "clear_keybuf"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clear_keybuf/"
description: "clear_keybuf – Clears the keyboard buffer. Allegro game programming library."
---

<p>clear_keybuf – Clears the keyboard buffer. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void clear_keybuf();</code></pre><h2>DESCRIPTION</h2>
<p>Empties the keyboard buffer. Usually you want to use this in your program before reading keys to avoid previously buffered keys to be returned by calls to readkey() or ureadkey().</p>
 <h2>SEE ALSO</h2>
<p><b>install_keyboard</b>(3alleg4), <b>keypressed</b>(3alleg4), <b>readkey</b>(3alleg4), <b>ureadkey</b>(3alleg4)</p>

---
title: "simulate_ukeypress(3)"
name: "simulate_ukeypress"
section: "3"
letter: "s"
url: "/docs/linux/man/3-simulate_ukeypress/"
description: "simulate_ukeypress – Stuffs an unicode key into the keyboard buffer. Allegro game programming library."
---

<p>simulate_ukeypress – Stuffs an unicode key into the keyboard buffer. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void simulate_ukeypress(int key, int scancode);</code></pre><h2>DESCRIPTION</h2>
<p>Stuffs a key into the keyboard buffer, just as if the user had pressed it. The parameter is in the same format returned by ureadkey(). Example:</p>

<pre>   /* We ignore the scancode simulation. */
   simulate_ukeypress(0x00DF, 0);
   if (ureadkey(&amp;scancode) == 0x00DF)
      allegro_message(&quot;You simulated sharp s\n&quot;);</pre>
 <h2>SEE ALSO</h2>
<p><b>install_keyboard</b>(3alleg4), <b>simulate_keypress</b>(3alleg4), <b>keypressed</b>(3alleg4), <b>ureadkey</b>(3alleg4)</p>

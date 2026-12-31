---
title: "simulate_keypress(3)"
name: "simulate_keypress"
section: "3"
letter: "s"
url: "/docs/linux/man/3-simulate_keypress/"
description: "simulate_keypress – Stuffs a key into the keyboard buffer. Allegro game programming library."
---

<p>simulate_keypress – Stuffs a key into the keyboard buffer. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void simulate_keypress(int key);</code></pre><h2>DESCRIPTION</h2>
<p>Stuffs a key into the keyboard buffer, just as if the user had pressed it. The parameter is in the same format returned by readkey(). Example:</p>

<pre>   simulate_keypress(KEY_SPACE &lt;&lt; 8);
   if (readkey() == (KEY_SPACE &lt;&lt; 8))
      allegro_message(&quot;You simulated Alt+Space\n&quot;);</pre>
 <h2>SEE ALSO</h2>
<p><b>install_keyboard</b>(3alleg4), <b>simulate_ukeypress</b>(3alleg4), <b>keypressed</b>(3alleg4), <b>readkey</b>(3alleg4)</p>

---
title: "set_keyboard_rate(3)"
name: "set_keyboard_rate"
section: "3"
letter: "s"
url: "/docs/linux/man/3-set_keyboard_rate/"
description: "set_keyboard_rate – Sets the keyboard repeat rate. Allegro game programming library."
---

<p>set_keyboard_rate – Sets the keyboard repeat rate. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void set_keyboard_rate(int delay, int repeat);</code></pre><h2>DESCRIPTION</h2>
<p>Sets the keyboard repeat rate. Times are given in milliseconds. Passing zero times will disable the key repeat.</p>
 <h2>SEE ALSO</h2>
<p><b>install_keyboard</b>(3alleg4), <b>readkey</b>(3alleg4), <b>ureadkey</b>(3alleg4)</p>

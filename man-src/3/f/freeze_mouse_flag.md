---
title: "freeze_mouse_flag(3)"
name: "freeze_mouse_flag"
section: "3"
letter: "f"
url: "/docs/linux/man/3-freeze_mouse_flag/"
description: "freeze_mouse_flag – Flag to avoid redrawing the mouse pointer. Allegro game programming library."
---

<p>freeze_mouse_flag – Flag to avoid redrawing the mouse pointer. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
extern volatile int freeze_mouse_flag;</code></pre><h2>DESCRIPTION</h2>
<p>If this flag is set, the mouse pointer won't be redrawn when the mouse moves. This can avoid the need to hide the pointer every time you draw to the screen, as long as you make sure your drawing doesn't overlap with the current pointer position.</p>
 <h2>SEE ALSO</h2>
<p><b>show_mouse</b>(3alleg4)</p>

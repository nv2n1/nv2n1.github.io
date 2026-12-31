---
title: "set_mouse_range(3)"
name: "set_mouse_range"
section: "3"
letter: "s"
url: "/docs/linux/man/3-set_mouse_range/"
description: "set_mouse_range – Sets the area of the screen restricting mouse movement. Allegro game programming library."
---

<p>set_mouse_range – Sets the area of the screen restricting mouse movement. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void set_mouse_range(int x1, int y1, int x2, int y2);</code></pre><h2>DESCRIPTION</h2>
<p>Sets the area of the screen within which the mouse can move. Pass the top left corner and the bottom right corner (inclusive). If you don't call this function the range defaults to (0, 0, SCREEN_W-1, SCREEN_H-1).</p>
 <h2>SEE ALSO</h2>
<p><b>install_mouse</b>(3alleg4), <b>set_mouse_speed</b>(3alleg4), <b>position_mouse</b>(3alleg4)</p>

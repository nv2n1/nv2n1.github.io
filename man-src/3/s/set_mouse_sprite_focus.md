---
title: "set_mouse_sprite_focus(3)"
name: "set_mouse_sprite_focus"
section: "3"
letter: "s"
url: "/docs/linux/man/3-set_mouse_sprite_focus/"
description: "set_mouse_sprite_focus – Sets the mouse sprite focus. Allegro game programming library."
---

<p>set_mouse_sprite_focus – Sets the mouse sprite focus. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void set_mouse_sprite_focus(int x, int y);</code></pre><h2>DESCRIPTION</h2>
<p>The mouse focus is the bit of the pointer that represents the actual mouse position, ie. the (mouse_x, mouse_y) position. By default this is the top left corner of the arrow, but if you are using a different mouse pointer you might need to alter it.</p>
 <h2>SEE ALSO</h2>
<p><b>set_mouse_sprite</b>(3alleg4), <b>exmouse</b>(3alleg4)</p>

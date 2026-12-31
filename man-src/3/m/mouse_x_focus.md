---
title: "mouse_x_focus(3)"
name: "mouse_x_focus"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mouse_x_focus/"
description: "mouse_sprite, mouse_x_focus, mouse_y_focus – Global variable with the mouse sprite and focus point. Allegro game programming library."
---

<p>mouse_sprite, mouse_x_focus, mouse_y_focus – Global variable with the mouse sprite and focus point. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
extern BITMAP *mouse_sprite;
extern int mouse_x_focus;
extern int mouse_y_focus;</code></pre><h2>DESCRIPTION</h2>
<p>Global variables containing the current mouse sprite and the focus point. These are read-only, and only to be modified using the set_mouse_sprite() and set_mouse_sprite_focus() functions.</p>
 <h2>SEE ALSO</h2>
<p><b>set_mouse_sprite</b>(3alleg4), <b>set_mouse_sprite_focus</b>(3alleg4)</p>

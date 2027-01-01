---
title: "mouse_on_screen(3)"
name: "mouse_on_screen"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mouse_on_screen/"
description: "mouse_on_screen – Tells you whether the mouse pointer is currently on screen. Allegro game programming library."
---

<p>mouse_on_screen – Tells you whether the mouse pointer is currently on screen. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int mouse_on_screen();</code></pre><h2>DESCRIPTION</h2>
<p>This function can be useful to prevent having two mouse pointers on the screen at the same time when running your program in windowed mode and drawing the mouse pointer yourself. Other possible uses include the ability to pause your game when the mouse goes off of the window, or only scrolling the view when the pointer is near the edge of the window, but not while off of the window.</p>
<p>Example :</p>

<pre>   if (mouse_on_screen()) {draw_sprite(buffer , mouse_sprite , mouse_x , mouse_y);}
   </pre>
 <h2>RETURN VALUE</h2>
<p>Returns 0 if the mouse pointer is off of the screen, or non-zero otherwise.</p>

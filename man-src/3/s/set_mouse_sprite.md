---
title: "set_mouse_sprite(3)"
name: "set_mouse_sprite"
section: "3"
letter: "s"
url: "/docs/linux/man/3-set_mouse_sprite/"
description: "set_mouse_sprite – Sets the mouse sprite. Allegro game programming library."
---

<p>set_mouse_sprite – Sets the mouse sprite. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void set_mouse_sprite(BITMAP *sprite);</code></pre><h2>DESCRIPTION</h2>
<p>You don't like Allegro's mouse pointer? No problem. Use this function to supply an alternative of your own. If you change the pointer and then want to get Allegro's lovely arrow back again, call set_mouse_sprite(NULL).</p>
<p>As a bonus, set_mouse_sprite(NULL) uses the current palette in choosing colors for the arrow. So if your arrow mouse sprite looks ugly after changing the palette, call set_mouse_sprite(NULL).</p>
 <h2>SEE ALSO</h2>
<p><b>install_mouse</b>(3alleg4), <b>show_mouse</b>(3alleg4), <b>set_mouse_sprite_focus</b>(3alleg4), <b>exmouse</b>(3alleg4)</p>

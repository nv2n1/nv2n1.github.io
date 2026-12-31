---
title: "set_mouse_cursor_bitmap(3)"
name: "set_mouse_cursor_bitmap"
section: "3"
letter: "s"
url: "/docs/linux/man/3-set_mouse_cursor_bitmap/"
description: "set_mouse_cursor_bitmap – Changes the image Allegro uses for mouse cursors."
---

<p>set_mouse_cursor_bitmap – Changes the image Allegro uses for mouse cursors.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void set_mouse_cursor_bitmap(int cursor, BITMAP *bmp);</code></pre><h2>DESCRIPTION</h2>
<p>This function changes the cursor image Allegro uses if select_mouse_cursor() is called but no native operating system cursor can be used, e.g. because you did not call enable_hardware_cursor().</p>
<p>The cursor argument can be one of:</p>
<p><b>MOUSE_CURSOR_ALLEGRO</b> <b>MOUSE_CURSOR_ARROW</b> <b>MOUSE_CURSOR_BUSY</b> <b>MOUSE_CURSOR_QUESTION</b> <b>MOUSE_CURSOR_EDIT</b></p>
<p>but not MOUSE_CURSOR_NONE.</p>
<p>The bmp argument can either point to a valid bitmap or it can be NULL. Passing a bitmap makes Allegro use that image in place of its own default substitution (should the operating system's native cursor be unavailable). The bitmap must remain available for the duration in which it could be used. Passing NULL lets Allegro revert to its default substitutions.</p>
<p>The effect of this function will not be apparent until show_mouse() is called.</p>
 <h2>SEE ALSO</h2>
<p><b>install_mouse</b>(3alleg4), <b>show_mouse</b>(3alleg4), <b>set_mouse_sprite</b>(3alleg4), <b>gfx_capabilities</b>(3alleg4), <b>enable_hardware_cursor</b>(3alleg4), <b>show_os_cursor</b>(3alleg4)</p>

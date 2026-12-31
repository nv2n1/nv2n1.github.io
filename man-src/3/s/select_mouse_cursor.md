---
title: "select_mouse_cursor(3)"
name: "select_mouse_cursor"
section: "3"
letter: "s"
url: "/docs/linux/man/3-select_mouse_cursor/"
description: "select_mouse_cursor – Tells Allegro to select software or hardware cursor drawing."
---

<p>select_mouse_cursor – Tells Allegro to select software or hardware cursor drawing.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void select_mouse_cursor(int cursor);</code></pre><h2>DESCRIPTION</h2>
<p>This function allows you to use the operating system's native mouse cursors rather than some custom cursor. You will need to enable this functionality by calling enable_hardware_cursor() beforehand. If the operating system does not support this functionality, or if it has not been enabled, then Allegro will substitute its own cursor images. You can change these substitute images using set_mouse_cursor_bitmap().</p>
<p>Note that the effects of this function are not apparent until show_mouse() is called.</p>
<p>To know whether the operating system's native cursor is being used, or if Allegro has made a substitution, you can check the GFX_SYSTEM_CURSOR flag in gfx_capabilities after calling show_mouse().</p>
<p>The cursor argument selects the type of cursor to be displayed:</p>
<p><b>MOUSE_CURSOR_NONE</b> Selects an invisible mouse cursor. In that sense, it is similar to calling show_mouse(NULL);</p>
<p><b>MOUSE_CURSOR_ALLEGRO</b> Selects the custom Allegro cursor, i.e. the one that you set with set_mouse_sprite().</p>
<p><b>MOUSE_CURSOR_ARROW</b> The operating system default arrow cursor.</p>
<p><b>MOUSE_CURSOR_BUSY</b> The operating system default `busy' cursor (hourglass).</p>
<p><b>MOUSE_CURSOR_QUESTION</b> The operating system default `question' cursor (arrow with question mark).</p>
<p><b>MOUSE_CURSOR_EDIT</b> The operating system default `edit' cursor (vertical bar).</p>
<p>Example:</p>

<pre>   /* initialize mouse sub-system */
   install_mouse();
   enable_hardware_cursor();
   
   /* Set busy pointer */
   select_mouse_cursor(MOUSE_CURSOR_BUSY);
   show_mouse(screen);
   
   /* Initialize stuff */
   ...
   
   /* Set normal arrow pointer */
   select_mouse_cursor(MOUSE_CURSOR_ARROW);
   </pre>
 <h2>SEE ALSO</h2>
<p><b>install_mouse</b>(3alleg4), <b>show_mouse</b>(3alleg4), <b>set_mouse_sprite</b>(3alleg4), <b>gfx_capabilities</b>(3alleg4), <b>enable_hardware_cursor</b>(3alleg4), <b>set_mouse_cursor_bitmap</b>(3alleg4), <b>show_os_cursor</b>(3alleg4), <b>exsyscur</b>(3alleg4)</p>

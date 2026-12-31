---
title: "show_mouse(3)"
name: "show_mouse"
section: "3"
letter: "s"
url: "/docs/linux/man/3-show_mouse/"
description: "show_mouse – Tells Allegro to display a mouse pointer on the screen."
---

<p>show_mouse – Tells Allegro to display a mouse pointer on the screen.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void show_mouse(BITMAP *bmp);</code></pre><h2>DESCRIPTION</h2>
<p>Tells Allegro to display a mouse pointer on the screen. This will only work if the timer module has been installed. The mouse pointer will be drawn onto the specified bitmap, which should normally be `screen' (see later for information about bitmaps). To hide the mouse pointer, call show_mouse(NULL).</p>
<p>Warning: if you draw anything onto the screen while the pointer is visible, a mouse movement interrupt could occur in the middle of your drawing operation. If this happens the mouse buffering and graphics drawing code will get confused and will leave 'mouse droppings' all over the screen. To prevent this, you must make sure you turn off the mouse pointer whenever you draw onto the screen. This is not needed if you are using a hardware cursor.</p>
<p>Note: you must not be showing a mouse pointer on a bitmap at the time that the bitmap is destroyed with destroy_bitmap(), e.g. call show_mouse(NULL); before destroying the bitmap. This does not apply to `screen' since you never destroy `screen' with destroy_bitmap().</p>
 <h2>SEE ALSO</h2>
<p><b>install_mouse</b>(3alleg4), <b>install_timer</b>(3alleg4), <b>set_mouse_sprite</b>(3alleg4), <b>scare_mouse</b>(3alleg4), <b>freeze_mouse_flag</b>(3alleg4), <b>show_os_cursor</b>(3alleg4), <b>exmouse</b>(3alleg4), <b>expal</b>(3alleg4), <b>exshade</b>(3alleg4), <b>exspline</b>(3alleg4), <b>exsyscur</b>(3alleg4)</p>

---
title: "tickit_window_get_geometry(3)"
name: "tickit_window_get_geometry"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_window_get_geometry/"
description: "tickit_window_get_geometry – query the size and position of a window"
---

<p>tickit_window_get_geometry – query the size and position of a window</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
TickitRect tickit_window_get_geometry(const TickitWindow *win);
int tickit_window_top(const TickitWindow *win);
int tickit_window_left(const TickitWindow *win);
int tickit_window_lines(const TickitWindow *win);
int tickit_window_cols(const TickitWindow *win);
int tickit_window_bottom(const TickitWindow *win);
int tickit_window_right(const TickitWindow *win);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_window_get_geometry</b>() returns the size and position within its immediate parent of the given window. When invoked on a root window, its top left corner will be at zero, and its size will give the size of the underlying terminal.</p>
<p>The four convenience accessors return the four fields of the rectangle structure immediately. They may be implemented as macros.</p>
<p><b>tickit_window_bottom</b>() gives the line number in the parent where the window stops (i.e. the first line after its content). <b>tickit_window_right</b>() gives the column number in the parent where the window stops.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_window_get_geometry</b>() returns a <b>TickitRect</b> structure. The other functions return integers.</p> <h2>SEE ALSO</h2>
<p><b>tickit_window_new</b>(3), <b>tickit_window_get_abs_geometry</b>(3), <b>tickit_window_set_geometry</b>(3), <b>tickit_window</b>(7), <b>tickit_rect</b>(7), <b>tickit</b>(7)</p>

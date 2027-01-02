---
title: "tickit_window_set_geometry(3)"
name: "tickit_window_set_geometry"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_window_set_geometry/"
description: "tickit_window_set_geometry – set the size and position of a window"
---

<p>tickit_window_set_geometry – set the size and position of a window</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
void tickit_window_set_geometry(TickitWindow *win, TickitRect geom);
void tickit_window_resize(TickitWindow *win, int lines, int cols);
void tickit_window_reposition(TickitWindow * win, int top, int left);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_window_set_geometry</b>() sets the size and position of the given window to the details given in the rectangle structure. The position is relative to the window's immediate parent. The window does not have to be entirely contained within the parent; it is allowed to overlap any of the four edges, or even sit entirely outside of the parent. Content rendering and input events will be clipped to the bounds of its parent (and thus any ancestors up to the root) in any case.</p>
<p>This function causes a <b>TICKIT_EV_GEOMCHANGE</b> event to occur at the next tick, if the geometry was actually changed. If none of the four fields are modified then no event occurs; thus it is safe to call it optimistically to update the required size in case it has changed.</p>
<p><b>tickit_window_resize</b>() and <b>tickit_window_reposition</b>() are shortcut functions that take two integer arguments directly for changing just the size, or just the origin position of the window.</p> <h2>RETURN VALUE</h2>
<p>These functions return no value.</p> <h2>SEE ALSO</h2>
<p><b>tickit_window_new</b>(3), <b>tickit_window_get_geometry</b>(3), <b>tickit_window_bind_event</b>(3), <b>tickit_window</b>(7), <b>tickit</b>(7)</p>

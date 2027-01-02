---
title: "tickit_window_set_cursor_position(3)"
name: "tickit_window_set_cursor_position"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_window_set_cursor_position/"
description: "tickit_window_set_cursor_position, tickit_window_set_cursor_visible, tickit_window_set_cursor_shape – modify the cursor state on a window"
---

<p>tickit_window_set_cursor_position, tickit_window_set_cursor_visible, tickit_window_set_cursor_shape – modify the cursor state on a window</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
void tickit_window_set_cursor_position(TickitWindow *win, int line, int col);
void tickit_window_set_cursor_visible(TickitWindow *win, bool visible);
void tickit_window_set_cursor_shape(TickitWindow *win, TickitCursorShape shape);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_window_set_cursor_position</b>() sets the position within the given window where the terminal cursor would be displayed, if the window has the focus.</p>
<p><b>tickit_window_set_cursor_visible</b>() sets whether the terminal cursor is visible when the given window has the focus.</p>
<p><b>tickit_window_set_cursor_shape</b>() sets what shape the terminal cursor will have if the given window has the focus.</p>
<p>Note that none of these functions actually affect the input focus directly, they simply set what the state of the cursor will be if the given window has the input focus. To set the input focus, see <b>tickit_window_take_focus</b>(3).</p> <h2>RETURN VALUE</h2>
<p>These functions all return no value.</p> <h2>SEE ALSO</h2>
<p><b>tickit_window_new</b>(3), <b>tickit_window_take_focus</b>(3), <b>tickit_window</b>(7), <b>tickit_rect</b>(7), <b>tickit</b>(7)</p>

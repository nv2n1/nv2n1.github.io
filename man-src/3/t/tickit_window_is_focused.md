---
title: "tickit_window_is_focused(3)"
name: "tickit_window_is_focused"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_window_is_focused/"
description: "tickit_window_take_focus, tickit_window_is_focused – control the input focus"
---

<p>tickit_window_take_focus, tickit_window_is_focused – control the input focus</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
void tickit_window_take_focus(TickitWindow *win);
bool tickit_window_is_focused(const TickitWindow *win);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_window_take_focus</b>() requests that the given window take the input focus, causing respectively the parent to take focus, recursively to the root. The terminal cursor will then take the properties defined by the given window. This results in a <b>TICKIT_EV_FOCUS</b> event being delivered to the previous owner of the focus, as well as to the given window.</p>
<p><b>tickit_window_is_focused</b>() returns true if the given window currently has the input focus.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_window_take_focus</b>() returns no value. <b>tickit_window_is_focused</b>() returns a boolean.</p> <h2>SEE ALSO</h2>
<p><b>tickit_window_new</b>(3), <b>tickit_window_set_cursor_position</b>(3), <b>tickit_window_set_focus_child_notify</b>(3), <b>tickit_window_bind_event</b>(3), <b>tickit_window</b>(7), <b>tickit</b>(7)</p>

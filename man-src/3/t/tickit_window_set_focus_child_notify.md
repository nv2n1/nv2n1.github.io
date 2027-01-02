---
title: "tickit_window_set_focus_child_notify(3)"
name: "tickit_window_set_focus_child_notify"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_window_set_focus_child_notify/"
description: "tickit_window_set_focus_child_notify – control whether windows are informed of child focus changes"
---

<p>tickit_window_set_focus_child_notify – control whether windows are informed of child focus changes</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
void tickit_window_set_focus_child_notify(TickitWindow *win, bool notify);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_window_set_focus_child_notify</b>() sets the value of a setting on the given window which controls whether the window will receive <b>TICKIT_EV_FOCUS</b> events when its child windows change focus state (when true), or whether the only focus events it receives are ones relating to itself directly (when false).</p>
<p>This function is discouraged in favour of using the <b>TICKIT_WINCTL_FOCUS_CHILD_NOTIFY</b> window control with <b>tickit_window_setctl_int</b>(3).</p> <h2>RETURN VALUE</h2>
<p><b>tickit_window_set_focus_child_notify</b>() returns no value.</p> <h2>SEE ALSO</h2>
<p><b>tickit_window_new</b>(3), <b>tickit_window_take_focus</b>(3), <b>tickit_window_set_cursor_position</b>(3), <b>tickit_window_bind_event</b>(3), <b>tickit_window</b>(7), <b>tickit</b>(7)</p>

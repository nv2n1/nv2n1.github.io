---
title: "tickit_window_set_steal_input(3)"
name: "tickit_window_set_steal_input"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_window_set_steal_input/"
description: "tickit_window_set_steal_input – control whether windows steal all input events"
---

<p>tickit_window_set_steal_input – control whether windows steal all input events</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
bool tickit_window_is_steal_input(const TickitWindow *win);
void tickit_window_set_steal_input(TickitWindow *win, bool steal);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_window_is_steal_input</b>() returns the current state of the input-stealing setting on the window. If true, this causes the window to have special behaviour on input events that are likely to be useful to implement popup windows. Specifically, the window receives all key events on its parent even before the sibling with the input focus receives them, provided it is the front-most child of its parent. Additionally, the window will receive all mouse events, even those outside of its geometry.</p>
<p><b>tickit_window_set_steal_input</b>() changes the value of this setting.</p>
<p>The initial value is normally false, unless the <b>TICKIT_WINDOW_STEAL_INPUT</b> flag was passed to the <b>tickit_window_new</b>(3) function call that created the window.</p>
<p>This function is discouraged in favour of using the <b>TICKIT_WINCTL_STEAL_INPUT</b> window control with <b>tickit_window_setctl_int</b>(3).</p> <h2>RETURN VALUE</h2>
<p><b>tickit_window_is_steal_input</b>() returns a boolean. <b>tickit_window_set_steal_input</b>() returns no value.</p> <h2>SEE ALSO</h2>
<p><b>tickit_window_new</b>(3), <b>tickit_window</b>(7), <b>tickit</b>(7)</p>

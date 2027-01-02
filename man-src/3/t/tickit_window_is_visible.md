---
title: "tickit_window_is_visible(3)"
name: "tickit_window_is_visible"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_window_is_visible/"
description: "tickit_window_show, tickit_window_hide – control a window's visibility"
---

<p>tickit_window_show, tickit_window_hide – control a window's visibility</p> <h2>SYNOPSIS</h2>
<pre><code>void tickit_window_show(TickitWindow *win);
void tickit_window_hide(TickitWindow *win);
bool tickit_window_is_visible(TickitWindow *win);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_window_show</b>() makes the given window visible, allowing it to receive events and obscure lower sibling windows. This may cause it to receive <b>TICKIT_EV_EXPOSE</b> events when <b>tickit_window_flush</b>(3) is next called.</p>
<p><b>tickit_window_hide</b>() makes the given window non-visible, preventing it from receiving events and making it transparent to lower sibling windows, so their content is now visible. This may cause lower siblings to receive <b>TICKIT_EV_EXPOSE</b> events when <b>tickit_window_flush</b>(3) is next called.</p>
<p><b>tickit_window_is_visible</b>() tests whether the given window is visible within its immediate parent. This does not imply that it is actually visible to the terminal, as it may still have a hidden parent.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_window_show</b>() and <b>tickit_window_hide</b>() return no value. <b>tickit_window_is_visible</b>() returns a boolean.</p> <h2>SEE ALSO</h2>
<p><b>tickit_window_new</b>(3), <b>tickit_window_raise</b>(3), <b>tickit_window_bind_event</b>(3), <b>tickit_window_flush</b>(3), <b>tickit_window</b>(7), <b>tickit</b>(7)</p>

---
title: "tickit_window_raise_to_front(3)"
name: "tickit_window_raise_to_front"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_window_raise_to_front/"
description: "tickit_window_raise, tickit_window_lower – change window stacking order"
---

<p>tickit_window_raise, tickit_window_lower – change window stacking order</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
void tickit_window_raise(TickitWindow *win);
void tickit_window_raise_to_front(TickitWindow *win);
void tickit_window_lower(TickitWindow *win);
void tickit_window_lower_to_back(TickitWindow *win);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_window_raise</b>() brings the given window one level higher up in the stacking order in its parent. <b>tickit_window_raise_to_front</b>() brings the given window to the front of the stacking order in its parent. These functions may cause new areas of the given window or children of it to become exposed, and may result in <b>TICKIT_EV_EXPOSE</b> events when <b>tickit_window_flush</b>(3) is next called.</p>
<p><b>tickit_window_lower</b>() brings the given window one level lower down in the stacking order in its parent. <b>tickit_window_lower_to_back</b>() brings the given window to the back of the stacking order in its parent. These functions may cause new areas of other sibling windows or their children to become exposed, and may result in <b>TICKIT_EV_EXPOSE</b> events when <b>tickit_window_flush</b>(3) is next called.</p> <h2>RETURN VALUE</h2>
<p>These functions return no value.</p> <h2>SEE ALSO</h2>
<p><b>tickit_window_new</b>(3), <b>tickit_window_show</b>(3), <b>tickit_window_bind_event</b>(3), <b>tickit_window_flush</b>(3), <b>tickit_window</b>(7), <b>tickit</b>(7)</p>

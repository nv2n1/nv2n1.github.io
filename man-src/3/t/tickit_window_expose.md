---
title: "tickit_window_expose(3)"
name: "tickit_window_expose"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_window_expose/"
description: "tickit_window_expose – mark an area of a window for re-rendering"
---

<p>tickit_window_expose – mark an area of a window for re-rendering</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
void tickit_window_expose(TickitWindow *win, const TickitRect *exposed);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_window_expose</b>() marks the given area of the given window as needing to be re-rendered, causing it to receive a <b>TICKIT_EV_EXPOSE</b> event when <b>tickit_window_flush</b>(3) is next called. <i>exposed</i> may be <b>NULL</b>, indicating that the entire window should be exposed.</p>
<p>If the window, or any of its parents, are hidden, then this function has no effect. Otherwise, it enqueues the corresponding area on the root window as being damaged, causing an <b>TICKIT_EV_EXPOSE</b> event to propagate upwards from the root the next time <b>tickit_window_flush</b>(3) is called. This will propagate up to any window occupying that area, meaning that this window or others may receive it.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_window_expose</b>() returns no value.</p> <h2>SEE ALSO</h2>
<p><b>tickit_window_new</b>(3), <b>tickit_window_flush</b>(3), <b>tickit_window_bind_event</b>(3), <b>tickit_window</b>(7), <b>tickit</b>(7)</p>

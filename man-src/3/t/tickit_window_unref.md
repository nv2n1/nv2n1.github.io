---
title: "tickit_window_unref(3)"
name: "tickit_window_unref"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_window_unref/"
description: "tickit_window_ref, tickit_window_unref – adjust the refcount of a window"
---

<p>tickit_window_ref, tickit_window_unref – adjust the refcount of a window</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
TickitWindow *tickit_window_ref(TickitWindow *win);
void tickit_window_unref(TickitWindow *win);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_window_ref</b>() increments the stored refcount of the given window instance by one. It returns the pointer argument itself, so it is useful for chaining.</p>
<p><b>tickit_window_unref</b>() decrements the stored refcount of the given window instance by one. If the refcount drops to zero, the instance is destroyed. This will release any resources controlled by it and unbind all the bound event handlers, causing handlers to be invoked with the <b>TICKIT_EV_DESTROY</b> flag if appropriate.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_window_ref</b>() returns a window instance pointer. <b>tickit_window_unref</b>() returns no value.</p> <h2>SEE ALSO</h2>
<p><b>tickit_window_new</b>(3), <b>tickit_window</b>(7), <b>tickit</b>(7)</p>

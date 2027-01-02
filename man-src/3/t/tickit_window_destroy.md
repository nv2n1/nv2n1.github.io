---
title: "tickit_window_destroy(3)"
name: "tickit_window_destroy"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_window_destroy/"
description: "tickit_window_destroy – destroy a window instance"
---

<p>tickit_window_destroy – destroy a window instance</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
void tickit_window_destroy(TickitWindow *win);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_window_destroy</b>() destroys the given window instance and releases any resources controlled by it, recursively destroying any child windows of the given one as well. It will unbind all the bound event handlers, causing <b>TICKIT_EV_UNBIND</b> events if appropriate.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_window_destroy</b>() returns no value.</p> <h2>SEE ALSO</h2>
<p><b>tickit_window_new</b>(3), <b>tickit_window_bind_event</b>(3), <b>tickit_window_unbind_event_id</b>(3), <b>tickit_window</b>(7), <b>tickit</b>(7)</p>

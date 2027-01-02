---
title: "tickit_window_get_abs_geometry(3)"
name: "tickit_window_get_abs_geometry"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_window_get_abs_geometry/"
description: "tickit_window_get_abs_geometry – query the absolute position of a window"
---

<p>tickit_window_get_abs_geometry – query the absolute position of a window</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
TickitRect tickit_window_get_abs_geometry(const TickitWindow *win);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_window_get_abs_geometry</b>() returns a <b>TickitRect</b> structure containing the absolute position of the given window within the underlying terminal. For a root window or an immediate child of it, this will be the same as its position given by <b>tickit_window_get_geometry</b>(3). For further-nested children, this will take account of the position of its parents.</p>  <h2>SEE ALSO</h2>
<p><b>tickit_window_new</b>(3), <b>tickit_window_get_geometry</b>(3), <b>tickit_window_reposition</b>(3), <b>tickit_window</b>(7), <b>tickit</b>(7)</p>

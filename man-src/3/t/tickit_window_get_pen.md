---
title: "tickit_window_get_pen(3)"
name: "tickit_window_get_pen"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_window_get_pen/"
description: "tickit_window_get_pen, tickit_window_set_pen – manipulate the window's rendering pen"
---

<p>tickit_window_get_pen, tickit_window_set_pen – manipulate the window's rendering pen</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
TickitPen *tickit_window_get_pen(const TickitWindow *win);
void tickit_window_set_pen(TickitWindow *win, TickitPen pen);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_window_get_pen</b>() returns a pointer to the given window's pen instance. This pen instance is directly stored by the window. The application is permitted to modify this pen instance, though any modifications will not be observed until the window is next exposed for rendering.</p>
<p><b>tickit_window_set_pen</b>() stores a new pointer for a pen instance into the given window. The window retains a reference to that pen and increments the reference count on it. Any previous pen is unreferenced first.</p>
<p>Because the window stores what may be one of many references to the pen instance, applications that do modify the pen should be careful that such modifications do not adversely affect other users of the same pen.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_window_get_pen</b>() returns a pointer to a pen instance. <b>tickit_window_set_pen</b>() returns no value.</p> <h2>SEE ALSO</h2>
<p><b>tickit_window_new</b>(3), <b>tickit_window_expose</b>(3), <b>tickit_window</b>(7), <b>tickit_pen</b>(7), <b>tickit</b>(7)</p>

---
title: "tickit_window_get_children(3)"
name: "tickit_window_get_children"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_window_get_children/"
description: "tickit_window_children, tickit_window_get_children – obtain child windows from a window"
---

<p>tickit_window_children, tickit_window_get_children – obtain child windows from a window</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
size_t tickit_window_children(const TickitWindow *win);
size_t tickit_window_get_children(const TickitWindow *win,
    TickitWindow *children[], size_t n);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_window_children</b>() returns the number of immediate child windows the given window has.</p>
<p><b>tickit_window_get_children</b>() copies at most <i>n</i> child window pointers into the array given by <b>children</b>, and returns the number of pointers it copied (which may be fewer than the total stored, if the array was of insufficient size).</p> <h2>RETURN VALUE</h2>
<p><b>tickit_window_children</b>() and <b>tickit_window_get_children</b>() return integers giving the number of entries operated on.</p> <h2>SEE ALSO</h2>
<p><b>tickit_window_new</b>(3), <b>tickit_window_parent</b>(3), <b>tickit_window</b>(7), <b>tickit</b>(7)</p>

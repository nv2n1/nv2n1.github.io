---
title: "tickit_window_get_term(3)"
name: "tickit_window_get_term"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_window_get_term/"
description: "tickit_window_get_term – query the backing terminal of a window"
---

<p>tickit_window_get_term – query the backing terminal of a window</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
TickitTerm *tickit_window_get_term(const TickitWindow *win);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_window_get_term</b>() returns the backing terminal underlying a given window. This is the terminal instance that the window's root window was originally created using.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_window_get_term</b>() returns a pointer to a terminal instance.</p> <h2>SEE ALSO</h2>
<p><b>tickit_window_new_root</b>(3), <b>tickit_window_root</b>(3), <b>tickit_window</b>(7), <b>tickit</b>(7)</p>

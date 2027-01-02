---
title: "tickit_window_parent(3)"
name: "tickit_window_parent"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_window_parent/"
description: "tickit_window_parent, tickit_window_root – query the ancestry of a window"
---

<p>tickit_window_parent, tickit_window_root – query the ancestry of a window</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
TickitWindow *tickit_window_parent(const TickitWindow *win);
TickitWindow *tickit_window_root(const TickitWindow *win);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_window_parent</b>() returns a pointer to the given window's immediate parent instance (i.e. the one it was created from), or <b>NULL</b> if called on a root window instance.</p>
<p><b>tickit_window_root</b>() returns a pointer to the given window's ultimate root window instance. This may be the window itself, if called on a root window instance.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_window_parent</b>() and <b>tickit_window_root</b>() return pointers to window instances.</p> <h2>SEE ALSO</h2>
<p><b>tickit_window_new</b>(3), <b>tickit_window</b>(7), <b>tickit</b>(7)</p>

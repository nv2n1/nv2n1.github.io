---
title: "tickit_window_close(3)"
name: "tickit_window_close"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_window_close/"
description: "tickit_window_close – remove a window from the tree"
---

<p>tickit_window_close – remove a window from the tree</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
void tickit_window_close(TickitWindow *win);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_window_close</b>() removes a window from its parent, causing it to no longer affect rendering or receive input events in any way. After this is done the only operation that is defined any more is <b>tickit_window_unref</b>(3). The window may not be used for further drawing.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_window_close</b>() returns no value.</p> <h2>SEE ALSO</h2>
<p><b>tickit_window_new</b>(3), <b>tickit_window_hide</b>(3), <b>tickit_window</b>(7), <b>tickit</b>(7)</p>

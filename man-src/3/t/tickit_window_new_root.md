---
title: "tickit_window_new_root(3)"
name: "tickit_window_new_root"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_window_new_root/"
description: "tickit_window_new_root – create a new toplevel root window"
---

<p>tickit_window_new_root – create a new toplevel root window</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
TickitWindow *tickit_window_new_root(TickitTerm *term);</code></pre><p>Link with -ltickit.</p><h2>DEPRECATED</h2>
<p>This function is deprecated and should not be used in new programs. Instead, obtain the root window from the toplevel <b>Tickit</b> instance by calling <b>tickit_get_rootwin</b>(3).</p> <h2>DESCRIPTION</h2>
<p><b>tickit_window_new_root</b>() creates a new toplevel <b>TickitWindow</b> instance to represent the drawing area on the given terminal instance. The terminal instance is stored by the window itself, and is used for flushing the <b>TickitRenderBuffer</b> to when expose events occur. The root window will increase the reference count of its backing terminal by one; this reference will be dropped when the window is destroyed.</p>
<p>The root window behaves similar to other windows within the application, with the following differences:</p>
<ul> <li>Its position remains fixed at zero, and should not be set by the application.</li> <li>Its size is managed automatically by observing resize events from the underlying terminal instance, and should not be set by the application.</li> <li>It is initially fully-damaged after construction, and will have a pending expose event waiting to occur.</li>
</ul> <h2>RETURN VALUE</h2>
<p>If successful, <b>tickit_window_new_root</b>() returns a pointer to the new instance.</p> <h2>SEE ALSO</h2>
<p><b>tickit_window_new</b>(3), <b>tickit_window_get_term</b>(3), <b>tickit_window_bind_event</b>(3), <b>tickit_window_expose</b>(3), <b>tickit_window</b>(7), <b>tickit</b>(7)</p>

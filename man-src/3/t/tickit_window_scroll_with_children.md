---
title: "tickit_window_scroll_with_children(3)"
name: "tickit_window_scroll_with_children"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_window_scroll_with_children/"
description: "tickit_window_scroll, tickit_window_scrollrect – scroll the area of a window"
---

<p>tickit_window_scroll, tickit_window_scrollrect – scroll the area of a window</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
bool tickit_window_scroll(TickitWindow *win, int downward, int rightward);
bool tickit_window_scrollrect(TickitWindow *win, const TickitRect *rect,
         int downward, int rightward, TickitPen *pen);
bool tickit_window_scroll_with_children(TickitWindow *win,
         int downward, int rightward);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_window_scroll</b>() requests that the underlying terminal scroll the contents of the area corresponding to the visible region (or regions) of the given window by the given amount. This takes into account aspects of the visibility of the window, such as being obscured by siblings or siblings of ancestors, child windows, or whether the window or any parent is hidden. It returns <b>true</b> if it managed to perform the required scrolling, or <b>false</b> if not.</p>
<p><b>tickit_window_scrollrect</b>() requests that the terminal scroll the contents of the area corresponding to the given rectangle within the window, and otherwise works analogously to <b>tickit_window_scroll</b>(). If the <i>pen</i> argument is non-<b>NULL</b> then it is applied to the terminal before any erase operations within the window are performed, allowing a different background colour if set.</p>
<p><b>tickit_window_scroll_with_children</b>() is similar again, except that it does not consider obscuring regions by child windows; only siblings or siblings of ancestors. This is intended for scrolling a container of windows, which will move all of the sub-windows too. Note that this function does not actually move the child windows, it simply requests a scrolling operation on the underlying terminal.</p> <h2>RETURN VALUE</h2>
<p>These functions all return a boolean.</p> <h2>SEE ALSO</h2>
<p><b>tickit_window_new</b>(3), <b>tickit_window_set_geometry</b>(3), <b>tickit_window_expose</b>(3), <b>tickit_window</b>(7), <b>tickit</b>(7)</p>

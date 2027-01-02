---
title: "tickit_window_flush(3)"
name: "tickit_window_flush"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_window_flush/"
description: "tickit_window_flush – invoke pending events on the window hierarchy"
---

<p>tickit_window_flush – invoke pending events on the window hierarchy</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
void tickit_window_flush(TickitWindow *win);</code></pre><p>Link with -ltickit.</p><h2>DEPRECATED</h2>
<p>This function is deprecated and should not be used in new programs. Instead, obtain the root window from the toplevel <b>Tickit</b> instance by calling <b>tickit_get_rootwin</b>(3), and its pending events will automatically be managed by the toplevel instance <b>tickit_run</b>(3) function.</p> <h2>DESCRIPTION</h2>
<p><b>tickit_window_flush</b>() causes any pending activity in the window hierarchy to be performed. First it makes any window ordering changes that have been queued by <b>tickit_window_raise</b>(3) and <b>tickit_window_lower</b>(3), then fires any <b>TICKIT_EV_EXPOSE</b> events to render newly-exposed areas, before finally resetting the terminal cursor to the state required by whichever window has input focus. This function must be invoked on the root window instance.</p>
<p>An application working at the window level would typically use this function in conjunction with input even waiting, to drive the main loop of the core logic. Such a loop may look like:</p>

<pre>
  while(1) {
    tickit_window_flush(rootwin);
    tickit_term_input_wait_msec(term, -1);
  }
</pre>
<p>There is no adverse effect of calling this function when here are no pending events on the window instance. An application that makes use of multiple root windows across multiple terminal instances in a multi-head setup can safely invoke it on all the root windows at once.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_window_flush</b>() returns no value.</p> <h2>SEE ALSO</h2>
<p><b>tickit_window_new</b>(3), <b>tickit_window_expose</b>(3), <b>tickit_window_bind_event</b>(3), <b>tickit_window</b>(7), <b>tickit</b>(7)</p>

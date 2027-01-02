---
title: "tickit_watch_signal(3)"
name: "tickit_watch_signal"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_watch_signal/"
description: "tickit_watch_signal – invoke a callback when a POSIX signal is raised"
---

<p>tickit_watch_signal – invoke a callback when a POSIX signal is raised</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
typedef int TickitCallbackFn(Tickit *t, TickitEventflags flags,
    void *info, void *user);
void *tickit_watch_signal(Tickit *t, int signum, TickitBindFlags flags,
    TickitCallbackFn *fn, void *user);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_watch_signal</b>() registers a callback function to be invoked by the toplevel event loop when a POSIX signal is received by the process. A registered callback will be invoked by a running call to <b>tickit_run</b>(3). The callback function may be invoked more than once, if the signal is received multiple times. The <i>info</i> pointer will be <b>NULL</b>.</p>
<p>Multiple registrations may be made for the same signal number; when that signal is received all of them will be invoked in the order they exist in the queue. If registered with the <b>TICKIT_BIND_FIRST</b> flag, the callback will be inserted at the start of the queue, coming before others. If not, it is appended at the end.</p>
<p>If cancelled by <b>tickit_watch_cancel</b>(3) the callback function is invoked with just the <b>TICKIT_EV_UNBIND</b> flag if it had been registered with <b>TICKIT_BIND_UNBIND</b>.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_watch_signal</b>() returns an opaque identifier pointer.</p> <h2>SEE ALSO</h2>
<p><b>tickit_new_stdio</b>(3), <b>tickit_watch_io</b>(3), <b>tickit_watch_timer_after_msec</b>(3), <b>tickit_watch_timer_at_epoch</b>(3), <b>tickit_watch_later</b>(3), <b>tickit_watch_process</b>(3), <b>tickit_watch_cancel</b>(3), <b>tickit</b>(7)</p>

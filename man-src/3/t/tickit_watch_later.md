---
title: "tickit_watch_later(3)"
name: "tickit_watch_later"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_watch_later/"
description: "tickit_watch_later – invoke a callback at the next round of IO events"
---

<p>tickit_watch_later – invoke a callback at the next round of IO events</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
typedef int TickitCallbackFn(Tickit *t, TickitEventflags flags,
    void *info, void *user);
void *tickit_watch_later(Tickit *t, TickitBindFlags flags,
    TickitCallbackFn *fn, void *user);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_watch_later</b>() registers a callback function to be invoked by the toplevel event loop as it processes the next round of IO events. A registered callback will be invoked by a running call to <b>tickit_run</b>(3). The callback function will be invoked once, and then destroyed afterwards. The <i>info</i> pointer will be <b>NULL</b>.</p>
<p>When invoked, the callback function is always passed both <b>TICKIT_EV_FIRE</b> and <b>TICKIT_EV_UNBIND</b> flags to its <i>flags</i> argument. If the callback had been registered with the <b>TICKIT_BIND_DESTROY</b> flag, then it will also be invoked with the <b>TICKIT_EV_DESTROY</b> flag if it has not yet been invoked by the time the toplevel instance is destroyed.</p>
<p>If registered with the <b>TICKIT_BIND_FIRST</b> flag, the callback will be inserted at the start of the queue, coming before others. If not, it is appended at the end.</p>
<p>If cancelled by <b>tickit_watch_cancel</b>(3) the callback function is invoked with just the <b>TICKIT_EV_UNBIND</b> flag if it had been registered with <b>TICKIT_BIND_UNBIND</b>.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_watch_later</b>() returns an opaque identifier pointer.</p> <h2>SEE ALSO</h2>
<p><b>tickit_new_stdio</b>(3), <b>tickit_watch_io</b>(3), <b>tickit_watch_timer_after_msec</b>(3), <b>tickit_watch_timer_at_epoch</b>(3), <b>tickit_watch_signal</b>(3), <b>tickit_watch_process</b>(3), <b>tickit_watch_cancel</b>(3), <b>tickit</b>(7)</p>

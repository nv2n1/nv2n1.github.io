---
title: "tickit_watch_process(3)"
name: "tickit_watch_process"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_watch_process/"
description: "tickit_watch_process – invoke a callback when a child process terminates"
---

<p>tickit_watch_process – invoke a callback when a child process terminates</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
typedef struct {
  pid_t pid;
  int wstatus;
} TickitProcessWatchInfo;
typedef int TickitCallbackFn(Tickit *t, TickitEventflags flags,
    void *info, void *user);
void *tickit_watch_process(Tickit *t, pid_t pid, TickitBindFlags flags,
    TickitCallbackFn *fn, void *user);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_watch_process</b>() registers a callback function to be invoked by the toplevel event loop when a child process terminates. A registered callback will be invoked by a running call to <b>tickit_run</b>(3). The <i>info</i> pointer will point to a structure containing the process PID and exit status.</p>
<p>If registered with the <b>TICKIT_BIND_FIRST</b> flag, the callback will be inserted at the start of the queue, coming before others. If not, it is appended at the end.</p>
<p>If cancelled by <b>tickit_watch_cancel</b>(3) the callback function is invoked with just the <b>TICKIT_EV_UNBIND</b> flag if it had been registered with <b>TICKIT_BIND_UNBIND</b>.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_watch_process</b>() returns an opaque identifier pointer.</p> <h2>SEE ALSO</h2>
<p><b>tickit_new_stdio</b>(3), <b>tickit_watch_io</b>(3), <b>tickit_watch_timer_after_msec</b>(3), <b>tickit_watch_timer_at_epoch</b>(3), <b>tickit_watch_later</b>(3), <b>tickit_watch_signal</b>(3), <b>tickit_watch_cancel</b>(3), <b>tickit</b>(7)</p>

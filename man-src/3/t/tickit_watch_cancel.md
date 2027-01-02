---
title: "tickit_watch_cancel(3)"
name: "tickit_watch_cancel"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_watch_cancel/"
description: "tickit_watch_cancel – remove a previously-installed callback"
---

<p>tickit_watch_cancel – remove a previously-installed callback</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
void tickit_watch_cancel(Tickit *t, void *watch);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_watch_cancel</b>() removes a callback previously registered, by the identifier pointer returned when it was added. If it had been added with the <b>TICKIT_BIND_UNBIND</b> flag then it will be invoked with the <b>TICKIT_EV_UNBIND</b> as it is removed.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_watch_cancel</b>() returns no value.</p> <h2>SEE ALSO</h2>
<p><b>tickit_new_stdio</b>(3), <b>tickit_watch_timer_after_msec</b>(3), <b>tickit_watch_timer_at_epoch</b>(3), <b>tickit_watch_later</b>(3), <b>tickit_watch_signal</b>(3), <b>tickit_watch_process</b>(3), <b>tickit</b>(7)</p>

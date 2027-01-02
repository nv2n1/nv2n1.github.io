---
title: "tickit_term_input_check_timeout_msec(3)"
name: "tickit_term_input_check_timeout_msec"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_term_input_check_timeout_msec/"
description: "tickit_term_input_check_timeout_msec – terminal timeout behaviour"
---

<p>tickit_term_input_check_timeout_msec – terminal timeout behaviour</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
int tickit_term_input_check_timeout_msec(TickitTerm *tt);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_term_input_check_timeout_msec</b>() performs input-related timeout behaviour, used to handle multi-byte input events, the Escape key, and other things. It returns a value indicating the number of milliseconds of delay before it wishes to be called again. When called again, it may perform any timeout behaviours that are required, and either return another timeout delay, or -1 to indicate there is no longer a need for timeout. Calling it may result in <b>TICKIT_EV_KEY</b> events.</p>
<p>This function also invokes deferred <b>TICKIT_EV_RESIZE</b> events if enabled by <b>tickit_term_observe_sigwinch</b>(3).</p> <h2>RETURN VALUE</h2>
<p><b>tickit_term_input_check_timeout_msec</b>() returns a number indicating a timeout delay in milliseconds.</p> <h2>SEE ALSO</h2>
<p><b>tickit_term_build</b>(3), <b>tickit_term_input_push_bytes</b>(3), <b>tickit_term_bind_event</b>(3), <b>tickit_term</b>(7), <b>tickit</b>(7)</p>

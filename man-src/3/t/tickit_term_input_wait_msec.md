---
title: "tickit_term_input_wait_msec(3)"
name: "tickit_term_input_wait_msec"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_term_input_wait_msec/"
description: "tickit_term_input_wait_* – read more data from the terminal"
---

<p>tickit_term_input_wait_* – read more data from the terminal</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
void tickit_term_input_wait_msec(TickitTerm *tt, long msec);
void tickit_term_input_wait_tv(TickitTerm *tt, const struct timeval *timeout);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p>The <b>tickit_term_input_wait_*</b>() family of functions wait for at least one input event to be received, up until the maximum time given. Calling these functions may block if the underlying file descriptor is in blocking mode. They may result in <b>TICKIT_EV_KEY</b> or <b>TICKIT_EV_MOUSE</b> events being invoked.</p>
<p>These functions also invoke deferred <b>TICKIT_EV_RESIZE</b> events if enabled by <b>tickit_term_observe_sigwinch</b>(3).</p>
<p>The functions differ in how the timeout is specified. <b>tickit_term_input_wait_msec</b>() takes a time as an integer in milliseconds, or -1 to wait indefinitely. <b>tickit_term_input_wait_tv</b>() takes a time as a <i>struct timeval</i>, or <b>NULL</b> to wait indefinitely.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_term_input_wait_msec</b>() and <b>tickit_term_input_wait_tv</b>() return no value.</p> <h2>SEE ALSO</h2>
<p><b>tickit_term_build</b>(3), <b>tickit_term_input_readable</b>(3), <b>tickit_term_bind_event</b>(3), <b>tickit_term</b>(7), <b>tickit</b>(7)</p>

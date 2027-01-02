---
title: "tickit_term_input_readable(3)"
name: "tickit_term_input_readable"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_term_input_readable/"
description: "tickit_term_input_readable – read more data from the terminal"
---

<p>tickit_term_input_readable – read more data from the terminal</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
void tickit_term_input_readable(TickitTerm *tt);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_term_input_readable</b>() informs the terminal instance that more data is, or may be, available on the input file descriptor, and reads it. Calling this function may block if the underlying file descriptor is in blocking mode. It may result in <b>TICKIT_EV_KEY</b> or <b>TICKIT_EV_MOUSE</b> events being invoked.</p>
<p>This function also invokes deferred <b>TICKIT_EV_RESIZE</b> events if enabled by <b>tickit_term_observe_sigwinch</b>(3).</p> <h2>RETURN VALUE</h2>
<p><b>tickit_term_input_readable</b>() returns no value.</p> <h2>SEE ALSO</h2>
<p><b>tickit_term_build</b>(3), <b>tickit_term_input_push_bytes</b>(3), <b>tickit_term_bind_event</b>(3), <b>tickit_term</b>(7), <b>tickit</b>(7)</p>

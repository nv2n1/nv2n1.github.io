---
title: "tickit_term_input_push_bytes(3)"
name: "tickit_term_input_push_bytes"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_term_input_push_bytes/"
description: "tickit_term_input_push_bytes – supply more input data"
---

<p>tickit_term_input_push_bytes – supply more input data</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
void tickit_term_input_push_bytes(TickitTerm *tt, const char *bytes, size_t len);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_term_push_input_bytes</b>() supplies more data to the terminal instance, as if it had been read from a terminal file descriptor. Calling this function may result in <b>TICKIT_EV_KEY</b> or <b>TICKIT_EV_MOUSE</b> events being invoked.</p>
<p>This function also invokes deferred <b>TICKIT_EV_RESIZE</b> events if enabled by <b>tickit_term_observe_sigwinch</b>(3).</p> <h2>RETURN VALUE</h2>
<p><b>tickit_term_input_push_bytes</b>() returns no value.</p> <h2>SEE ALSO</h2>
<p><b>tickit_term_build</b>(3), <b>tickit_term_input_readable</b>(3), <b>tickit_term_bind_event</b>(3), <b>tickit_term</b>(7), <b>tickit</b>(7)</p>

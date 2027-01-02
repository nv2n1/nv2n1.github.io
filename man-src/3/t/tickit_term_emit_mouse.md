---
title: "tickit_term_emit_mouse(3)"
name: "tickit_term_emit_mouse"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_term_emit_mouse/"
description: "tickit_term_emit_key, tickit_term_emit_mouse – emit a fake key or mouse event"
---

<p>tickit_term_emit_key, tickit_term_emit_mouse – emit a fake key or mouse event</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
void tickit_term_emit_key(TickitTerm *tt, TickitKeyEventInfo *info);
void tickit_term_emit_mouse(TickitTerm *tt, TickitMouseEventInfo *info);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_term_emit_key</b>() invokes the event handler chain on the terminal instance, as if a key event had been received from the controlling terminal.<b>tickit_term_emit_mouse</b>() invokes the event handler chain on the terminal instance, as if a mouse event had been received from the controlling terminal.</p>
<p>In each case, the event handler chain runs with the usual semantics; each installed handler with the appropriate bit set in its event type mask will be invoked until one returns a true value. Any remaining handlers after this will not get to see the event.</p> <h2>SEE ALSO</h2>
<p><b>tickit_term_build</b>(3), <b>tickit_term_bind_event</b>(3), <b>tickit_term</b>(7), <b>tickit</b>(7)</p>

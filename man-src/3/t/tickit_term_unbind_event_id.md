---
title: "tickit_term_unbind_event_id(3)"
name: "tickit_term_unbind_event_id"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_term_unbind_event_id/"
description: "tickit_term_bind_event, tickit_term_unbind_event_id – add or remove event handlers"
---

<p>tickit_term_bind_event, tickit_term_unbind_event_id – add or remove event handlers</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
typedef int TickitTermEventFn(TickitTerm *tt, TickitEventFlags flags,
    void *info, void *user);
int tickit_term_bind_event(TickitTerm *tt, TickitTermEvent ev,
    TickitBindFlags flags,
    TickitTermEventFn *fn, void *user);
void tickit_term_unbind_event_id(TickitTerm *tt, int id);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_term_bind_event</b>() adds a new event handler to the list of handlers stored by the terminal, and returns an integer to identify this handler. This handler will be invoked for occurrences of the event given by the <i>ev</i> argument. When invoked, <i>func</i> will be passed the terminal instance, a flags bitmask, a pointer to an event information structure whose type depends on the event, and the user data pointer it was installed with.</p>
<p><b>tickit_term_unbind_event_id</b>() removes an event handler previously added, by the identifier returned when it was added, invoking it with the <b>TICKIT_EV_UNBIND</b> flag if it was installed with <b>TICKIT_BIND_UNBIND</b>.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_term_bind_event</b>() returns an identifier integer. <b>tickit_term_unbind_event_id</b>() returns no value.</p> <h2>SEE ALSO</h2>
<p><b>tickit_term_build</b>(3), <b>tickit_term</b>(7), <b>tickit</b>(7)</p>

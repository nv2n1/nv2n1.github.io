---
title: "al_unregister_event_source(3)"
name: "al_unregister_event_source"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_unregister_event_source/"
description: "al_unregister_event_source – Allegro 5 API"
---

<p>al_unregister_event_source – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_unregister_event_source(ALLEGRO_EVENT_QUEUE *queue,
   ALLEGRO_EVENT_SOURCE *source)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Unregister an event source with an event queue. If the event source is not actually registered with the event queue, nothing happens.</p>
<p>If the queue had any events in it which originated from the event source, they will no longer be in the queue after this call.</p> <h2>SEE ALSO</h2>
<p>al_register_event_source(3alleg5)</p>

---
title: "al_register_event_source(3)"
name: "al_register_event_source"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_register_event_source/"
description: "al_register_event_source – Allegro 5 API"
---

<p>al_register_event_source – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_register_event_source(ALLEGRO_EVENT_QUEUE *queue,
   ALLEGRO_EVENT_SOURCE *source)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Register the event source with the event queue specified. An event source may be registered with any number of event queues simultaneously, or none. Trying to register an event source with the same event queue more than once does nothing.</p> <h2>SEE ALSO</h2>
<p>al_unregister_event_source(3alleg5), ALLEGRO_EVENT_SOURCE(3alleg5)</p>

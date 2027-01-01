---
title: "al_create_event_queue(3)"
name: "al_create_event_queue"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_create_event_queue/"
description: "al_create_event_queue – Allegro 5 API"
---

<p>al_create_event_queue – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
ALLEGRO_EVENT_QUEUE *al_create_event_queue(void)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Create a new, empty event queue, returning a pointer to the newly created object if successful. Returns NULL on error.</p> <h2>SEE ALSO</h2>
<p>al_register_event_source(3alleg5), al_destroy_event_queue(3alleg5), ALLEGRO_EVENT_QUEUE(3alleg5)</p>

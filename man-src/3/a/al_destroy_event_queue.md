---
title: "al_destroy_event_queue(3)"
name: "al_destroy_event_queue"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_destroy_event_queue/"
description: "al_destroy_event_queue – Allegro 5 API"
---

<p>al_destroy_event_queue – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_destroy_event_queue(ALLEGRO_EVENT_QUEUE *queue)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Destroy the event queue specified. All event sources currently registered with the queue will be automatically unregistered before the queue is destroyed.</p>
<p>This function does nothing if queue is NULL. (since 5.2.9)</p> <h2>SEE ALSO</h2>
<p>al_create_event_queue(3alleg5), ALLEGRO_EVENT_QUEUE(3alleg5)</p>

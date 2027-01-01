---
title: "al_drop_next_event(3)"
name: "al_drop_next_event"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_drop_next_event/"
description: "al_drop_next_event – Allegro 5 API"
---

<p>al_drop_next_event – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_drop_next_event(ALLEGRO_EVENT_QUEUE *queue)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Drop (remove) the next event from the queue. If the queue is empty, nothing happens. Returns true if an event was dropped.</p> <h2>SEE ALSO</h2>
<p>al_flush_event_queue(3alleg5), al_is_event_queue_empty(3alleg5)</p>

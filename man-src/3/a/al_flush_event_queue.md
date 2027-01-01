---
title: "al_flush_event_queue(3)"
name: "al_flush_event_queue"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_flush_event_queue/"
description: "al_flush_event_queue – Allegro 5 API"
---

<p>al_flush_event_queue – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_flush_event_queue(ALLEGRO_EVENT_QUEUE *queue)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Drops all events, if any, from the queue.</p> <h2>SEE ALSO</h2>
<p>al_drop_next_event(3alleg5), al_is_event_queue_empty(3alleg5)</p>

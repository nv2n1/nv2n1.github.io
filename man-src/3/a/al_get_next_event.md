---
title: "al_get_next_event(3)"
name: "al_get_next_event"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_next_event/"
description: "al_get_next_event – Allegro 5 API"
---

<p>al_get_next_event – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_get_next_event(ALLEGRO_EVENT_QUEUE *queue, ALLEGRO_EVENT *ret_event)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Take the next event out of the event queue specified, and copy the contents into ret_event, returning true. The original event will be removed from the queue. If the event queue is empty, return false and the contents of ret_event are unspecified.</p> <h2>SEE ALSO</h2>
<p>ALLEGRO_EVENT(3alleg5), al_peek_next_event(3alleg5), al_wait_for_event(3alleg5)</p>

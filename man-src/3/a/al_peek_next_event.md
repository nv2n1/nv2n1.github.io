---
title: "al_peek_next_event(3)"
name: "al_peek_next_event"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_peek_next_event/"
description: "al_peek_next_event – Allegro 5 API"
---

<p>al_peek_next_event – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_peek_next_event(ALLEGRO_EVENT_QUEUE *queue, ALLEGRO_EVENT *ret_event)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Copy the contents of the next event in the event queue specified into ret_event and return true. The original event packet will remain at the head of the queue. If the event queue is actually empty, this function returns false and the contents of ret_event are unspecified.</p> <h2>SEE ALSO</h2>
<p>ALLEGRO_EVENT(3alleg5), al_get_next_event(3alleg5), al_drop_next_event(3alleg5)</p>

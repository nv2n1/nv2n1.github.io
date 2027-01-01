---
title: "al_wait_for_event_until(3)"
name: "al_wait_for_event_until"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_wait_for_event_until/"
description: "al_wait_for_event_until – Allegro 5 API"
---

<p>al_wait_for_event_until – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_wait_for_event_until(ALLEGRO_EVENT_QUEUE *queue,
   ALLEGRO_EVENT *ret_event, ALLEGRO_TIMEOUT *timeout)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Wait until the event queue specified is non-empty. If ret_event is not NULL, the first event in the queue will be copied into ret_event and removed from the queue. If ret_event is NULL the first event is left at the head of the queue.</p>
<p>timeout determines how long to wait. If the call times out, false is returned. Otherwise, if an event ocurred, true is returned.</p>
<p>For compatibility with all platforms, timeout must be 2,147,483.647 seconds or less.</p> <h2>SEE ALSO</h2>
<p>ALLEGRO_EVENT(3alleg5), ALLEGRO_TIMEOUT(3alleg5), al_init_timeout(3alleg5), al_wait_for_event(3alleg5), al_wait_for_event_timed(3alleg5)</p>

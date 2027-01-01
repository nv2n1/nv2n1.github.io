---
title: "al_wait_for_event_timed(3)"
name: "al_wait_for_event_timed"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_wait_for_event_timed/"
description: "al_wait_for_event_timed – Allegro 5 API"
---

<p>al_wait_for_event_timed – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_wait_for_event_timed(ALLEGRO_EVENT_QUEUE *queue,
   ALLEGRO_EVENT *ret_event, float secs)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Wait until the event queue specified is non-empty. If ret_event is not NULL, the first event in the queue will be copied into ret_event and removed from the queue. If ret_event is NULL the first event is left at the head of the queue.</p>
<p>secs determines approximately how many seconds to wait. If the call times out, false is returned. Otherwise, if an event ocurred, true is returned.</p>
<p>For compatibility with all platforms, secs must be 2,147,483.647 seconds or less.</p> <h2>SEE ALSO</h2>
<p>ALLEGRO_EVENT(3alleg5), al_wait_for_event(3alleg5), al_wait_for_event_until(3alleg5)</p>

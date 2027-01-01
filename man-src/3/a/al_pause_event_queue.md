---
title: "al_pause_event_queue(3)"
name: "al_pause_event_queue"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_pause_event_queue/"
description: "al_pause_event_queue – Allegro 5 API"
---

<p>al_pause_event_queue – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_pause_event_queue(ALLEGRO_EVENT_QUEUE *queue, bool pause)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Pause or resume accepting new events into the event queue (to resume, pass false for pause). Events already in the queue are unaffected.</p>
<p>While a queue is paused, any events which would be entered into the queue are simply ignored. This is an alternative to unregistering then re-registering all event sources from the event queue, if you just need to prevent events piling up in the queue for a while.</p> <h2>SEE ALSO</h2>
<p>al_is_event_queue_paused(3alleg5)</p> <h2>SINCE</h2>
<p>5.1.0</p>

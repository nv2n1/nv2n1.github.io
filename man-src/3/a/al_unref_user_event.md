---
title: "al_unref_user_event(3)"
name: "al_unref_user_event"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_unref_user_event/"
description: "al_unref_user_event – Allegro 5 API"
---

<p>al_unref_user_event – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_unref_user_event(ALLEGRO_USER_EVENT *event)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Decrease the reference count of a user-defined event. This must be called on any user event that you get from al_get_next_event(3alleg5), al_peek_next_event(3alleg5), al_wait_for_event(3alleg5), etc. which is reference counted. This function does nothing if the event is not reference counted.</p> <h2>SEE ALSO</h2>
<p>al_emit_user_event(3alleg5), ALLEGRO_USER_EVENT(3alleg5)</p>

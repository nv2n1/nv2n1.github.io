---
title: "al_destroy_user_event_source(3)"
name: "al_destroy_user_event_source"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_destroy_user_event_source/"
description: "al_destroy_user_event_source – Allegro 5 API"
---

<p>al_destroy_user_event_source – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_destroy_user_event_source(ALLEGRO_EVENT_SOURCE *src)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Destroy an event source initialised with al_init_user_event_source(3alleg5).</p>
<p>This does not free the memory, as that was user allocated to begin with.</p> <h2>SEE ALSO</h2>
<p>ALLEGRO_EVENT_SOURCE(3alleg5)</p>

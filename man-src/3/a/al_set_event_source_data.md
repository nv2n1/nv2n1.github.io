---
title: "al_set_event_source_data(3)"
name: "al_set_event_source_data"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_set_event_source_data/"
description: "al_set_event_source_data – Allegro 5 API"
---

<p>al_set_event_source_data – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_set_event_source_data(ALLEGRO_EVENT_SOURCE *source, intptr_t data)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Assign the abstract user data to the event source. Allegro does not use the data internally for anything; it is simply meant as a convenient way to associate your own data or objects with events.</p> <h2>SEE ALSO</h2>
<p>al_get_event_source_data(3alleg5)</p>

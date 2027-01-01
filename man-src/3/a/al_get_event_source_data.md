---
title: "al_get_event_source_data(3)"
name: "al_get_event_source_data"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_event_source_data/"
description: "al_get_event_source_data – Allegro 5 API"
---

<p>al_get_event_source_data – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
intptr_t al_get_event_source_data(const ALLEGRO_EVENT_SOURCE *source)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns the abstract user data associated with the event source. If no data was previously set, returns NULL.</p> <h2>SEE ALSO</h2>
<p>al_set_event_source_data(3alleg5)</p>

---
title: "ALLEGRO_EVENT_SOURCE(3)"
name: "allegro_event_source"
section: "3"
letter: "a"
url: "/docs/linux/man/3-allegro_event_source/"
description: "ALLEGRO_EVENT_SOURCE – Allegro 5 API"
---

<p>ALLEGRO_EVENT_SOURCE – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
typedef struct ALLEGRO_EVENT_SOURCE ALLEGRO_EVENT_SOURCE;
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>An event source is any object which can generate events. For example, an ALLEGRO_DISPLAY can generate events, and you can get the ALLEGRO_EVENT_SOURCE pointer from an ALLEGRO_DISPLAY with al_get_display_event_source(3alleg5).</p>
<p>You may create your own “user” event sources that emit custom events.</p> <h2>SEE ALSO</h2>
<p>ALLEGRO_EVENT(3alleg5), al_init_user_event_source(3alleg5), al_emit_user_event(3alleg5)</p>

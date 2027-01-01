---
title: "al_get_display_event_source(3)"
name: "al_get_display_event_source"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_display_event_source/"
description: "al_get_display_event_source – Allegro 5 API"
---

<p>al_get_display_event_source – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
ALLEGRO_EVENT_SOURCE *al_get_display_event_source(ALLEGRO_DISPLAY *display)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Retrieve the associated event source. See the [documentation on events]ALLEGRO_EVENT_DISPLAY_EXPOSE(3alleg5) for a list of the events displays will generate.</p>

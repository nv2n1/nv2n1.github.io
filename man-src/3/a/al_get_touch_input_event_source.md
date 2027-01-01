---
title: "al_get_touch_input_event_source(3)"
name: "al_get_touch_input_event_source"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_touch_input_event_source/"
description: "al_get_touch_input_event_source – Allegro 5 API"
---

<p>al_get_touch_input_event_source – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
ALLEGRO_EVENT_SOURCE *al_get_touch_input_event_source(void)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns the global touch input event source. This event source generates [touch input events]ALLEGRO_EVENT_TOUCH_BEGIN(3alleg5).</p> <h2>SINCE</h2>
<p>5.1.0</p> <h2>SEE ALSO</h2>
<p>ALLEGRO_EVENT_SOURCE(3alleg5), al_register_event_source(3alleg5)</p>

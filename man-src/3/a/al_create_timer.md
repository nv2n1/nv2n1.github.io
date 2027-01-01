---
title: "al_create_timer(3)"
name: "al_create_timer"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_create_timer/"
description: "al_create_timer – Allegro 5 API"
---

<p>al_create_timer – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
ALLEGRO_TIMER *al_create_timer(double speed_secs)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Allocates and initializes a timer. If successful, a pointer to a new timer object is returned, otherwise NULL is returned. <i>speed_secs</i> is in seconds per “tick”, and must be positive. The new timer is initially stopped and needs to be started with al_start_timer(3alleg5) before ALLEGRO_EVENT_TIMER(3alleg5) events are sent.</p>
<p>Usage note: typical granularity is on the order of microseconds, but with some drivers might only be milliseconds.</p> <h2>SEE ALSO</h2>
<p>al_start_timer(3alleg5), al_destroy_timer(3alleg5)</p>

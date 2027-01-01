---
title: "al_stop_timer(3)"
name: "al_stop_timer"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_stop_timer/"
description: "al_stop_timer – Allegro 5 API"
---

<p>al_stop_timer – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_stop_timer(ALLEGRO_TIMER *timer)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Stop the timer specified. The timer’s counter will stop incrementing and it will stop generating events. Stopping a timer that is already stopped does nothing.</p> <h2>SEE ALSO</h2>
<p>al_start_timer(3alleg5), al_get_timer_started(3alleg5), al_resume_timer(3alleg5)</p>

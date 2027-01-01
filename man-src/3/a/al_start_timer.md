---
title: "al_start_timer(3)"
name: "al_start_timer"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_start_timer/"
description: "al_start_timer – Allegro 5 API"
---

<p>al_start_timer – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_start_timer(ALLEGRO_TIMER *timer)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Start the timer specified. From then, the timer’s counter will increment at a constant rate, and it will begin generating events. Starting a timer that is already started does nothing. Starting a timer that was stopped will reset the timer’s counter, effectively restarting the timer from the beginning.</p> <h2>SEE ALSO</h2>
<p>al_stop_timer(3alleg5), al_get_timer_started(3alleg5), al_resume_timer(3alleg5)</p>

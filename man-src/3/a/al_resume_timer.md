---
title: "al_resume_timer(3)"
name: "al_resume_timer"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_resume_timer/"
description: "al_resume_timer – Allegro 5 API"
---

<p>al_resume_timer – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_resume_timer(ALLEGRO_TIMER *timer)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Resume the timer specified. From then, the timer’s counter will increment at a constant rate, and it will begin generating events. Resuming a timer that is already started does nothing. Resuming a stopped timer will not reset the timer’s counter (unlike al_start_timer(3alleg5)).</p> <h2>SEE ALSO</h2>
<p>al_start_timer(3alleg5), al_stop_timer(3alleg5), al_get_timer_started(3alleg5)</p>

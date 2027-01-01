---
title: "al_set_timer_count(3)"
name: "al_set_timer_count"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_set_timer_count/"
description: "al_set_timer_count – Allegro 5 API"
---

<p>al_set_timer_count – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_set_timer_count(ALLEGRO_TIMER *timer, int64_t new_count)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Set the timer’s counter value. The timer can be started or stopped. The count value may be positive or negative, but will always be incremented by +1 at each tick.</p> <h2>SEE ALSO</h2>
<p>al_get_timer_count(3alleg5), al_add_timer_count(3alleg5)</p>

---
title: "al_set_timer_speed(3)"
name: "al_set_timer_speed"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_set_timer_speed/"
description: "al_set_timer_speed – Allegro 5 API"
---

<p>al_set_timer_speed – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_set_timer_speed(ALLEGRO_TIMER *timer, double new_speed_secs)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Set the timer’s speed, i.e. the rate at which its counter will be incremented when it is started. This can be done when the timer is started or stopped. If the timer is currently running, it is made to look as though the speed change occurred precisely at the last tick.</p>
<p><i>speed_secs</i> has exactly the same meaning as with al_create_timer(3alleg5).</p> <h2>SEE ALSO</h2>
<p>al_get_timer_speed(3alleg5)</p>

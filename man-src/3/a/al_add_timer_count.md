---
title: "al_add_timer_count(3)"
name: "al_add_timer_count"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_add_timer_count/"
description: "al_add_timer_count – Allegro 5 API"
---

<p>al_add_timer_count – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_add_timer_count(ALLEGRO_TIMER *timer, int64_t diff)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Add <i>diff</i> to the timer’s counter value. This is similar to writing:</p>
<dl> 
 
<dd> <pre>al_set_timer_count(timer, al_get_timer_count(timer) + diff);
    </pre> </dd>
</dl>
<p>except that the addition is performed atomically, so no ticks will be lost.</p> <h2>SEE ALSO</h2>
<p>al_set_timer_count(3alleg5)</p>

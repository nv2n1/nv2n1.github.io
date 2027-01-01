---
title: "al_destroy_timer(3)"
name: "al_destroy_timer"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_destroy_timer/"
description: "al_destroy_timer – Allegro 5 API"
---

<p>al_destroy_timer – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_destroy_timer(ALLEGRO_TIMER *timer)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Uninstall the timer specified. If the timer is started, it will automatically be stopped before uninstallation. It will also automatically unregister the timer with any event queues.</p>
<p>Does nothing if passed the NULL pointer.</p> <h2>SEE ALSO</h2>
<p>al_create_timer(3alleg5)</p>

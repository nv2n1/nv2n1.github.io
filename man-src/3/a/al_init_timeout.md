---
title: "al_init_timeout(3)"
name: "al_init_timeout"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_init_timeout/"
description: "al_init_timeout – Allegro 5 API"
---

<p>al_init_timeout – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_init_timeout(ALLEGRO_TIMEOUT *timeout, double seconds)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Set timeout value of some number of seconds after the function call.</p>
<p>For compatibility with all platforms, seconds must be 2,147,483.647 seconds or less.</p> <h2>SEE ALSO</h2>
<p>ALLEGRO_TIMEOUT(3alleg5), al_wait_for_event_until(3alleg5)</p>

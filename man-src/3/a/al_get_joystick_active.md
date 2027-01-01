---
title: "al_get_joystick_active(3)"
name: "al_get_joystick_active"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_joystick_active/"
description: "al_get_joystick_active – Allegro 5 API"
---

<p>al_get_joystick_active – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_get_joystick_active(ALLEGRO_JOYSTICK *joy)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Return if the joystick handle is “active”, i.e. in the current configuration, the handle represents some physical device plugged into the system. al_get_joystick(3alleg5) returns active handles. After reconfiguration, active handles may become inactive, and vice versa.</p> <h2>SEE ALSO</h2>
<p>al_reconfigure_joysticks(3alleg5)</p>

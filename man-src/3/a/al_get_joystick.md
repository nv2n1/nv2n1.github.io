---
title: "al_get_joystick(3)"
name: "al_get_joystick"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_joystick/"
description: "al_get_joystick – Allegro 5 API"
---

<p>al_get_joystick – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
ALLEGRO_JOYSTICK * al_get_joystick(int num)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Get a handle for a joystick on the system. The number may be from 0 to al_get_num_joysticks(3alleg5)-1. If successful a pointer to a joystick object is returned, which represents a physical device. Otherwise NULL is returned.</p>
<p>The handle and the index are only incidentally linked. After al_reconfigure_joysticks(3alleg5) is called, al_get_joystick(3alleg5) may return handles in a different order, and handles which represent disconnected devices will not be returned.</p> <h2>SEE ALSO</h2>
<p>al_get_num_joysticks(3alleg5), al_reconfigure_joysticks(3alleg5), al_get_joystick_active(3alleg5)</p>

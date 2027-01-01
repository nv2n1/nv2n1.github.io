---
title: "al_get_joystick_num_axes(3)"
name: "al_get_joystick_num_axes"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_joystick_num_axes/"
description: "al_get_joystick_num_axes – Allegro 5 API"
---

<p>al_get_joystick_num_axes – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
int al_get_joystick_num_axes(ALLEGRO_JOYSTICK *joy, int stick)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Return the number of axes on the given “stick”. If the stick doesn’t exist, 0 is returned.</p> <h2>SEE ALSO</h2>
<p>al_get_joystick_num_sticks(3alleg5)</p>

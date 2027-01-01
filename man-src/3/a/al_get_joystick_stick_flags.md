---
title: "al_get_joystick_stick_flags(3)"
name: "al_get_joystick_stick_flags"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_joystick_stick_flags/"
description: "al_get_joystick_stick_flags – Allegro 5 API"
---

<p>al_get_joystick_stick_flags – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
int al_get_joystick_stick_flags(ALLEGRO_JOYSTICK *joy, int stick)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Return the flags of the given “stick”. If the stick doesn’t exist, NULL is returned. Indices begin from 0.</p> <h2>SEE ALSO</h2>
<p>ALLEGRO_JOYFLAGS(3alleg5)</p>

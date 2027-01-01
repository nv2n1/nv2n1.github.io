---
title: "al_get_joystick_button_name(3)"
name: "al_get_joystick_button_name"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_joystick_button_name/"
description: "al_get_joystick_button_name – Allegro 5 API"
---

<p>al_get_joystick_button_name – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
const char *al_get_joystick_button_name(ALLEGRO_JOYSTICK *joy, int button)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Return the name of the given button. If the button doesn’t exist, NULL is returned. Indices begin from 0.</p> <h2>SEE ALSO</h2>
<p>al_get_joystick_stick_name(3alleg5), al_get_joystick_axis_name(3alleg5), al_get_joystick_num_buttons(3alleg5)</p>

---
title: "al_get_joystick_type(3)"
name: "al_get_joystick_type"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_joystick_type/"
description: "al_get_joystick_type – Allegro 5 API"
---

<p>al_get_joystick_type – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
ALLEGRO_JOYSTICK_TYPE al_get_joystick_type(ALLEGRO_JOYSTICK *joy)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns the joystick type. If the type is ALLEGRO_JOYSTICK_TYPE_GAMEPAD, then you can use the ALLEGRO_GAMEPAD_BUTTON(3alleg5) and ALLEGRO_GAMEPAD_STICK(3alleg5) to interpret the button/stick events and states more easily. Joystick types will typically be unknown unless al_set_joystick_mappings(3alleg5) is called first.</p> <h2>SINCE</h2>
<p>5.2.11</p> <h2>SEE ALSO</h2>
<p>al_set_joystick_mappings(3alleg5), ALLEGRO_JOYSTICK_TYPE(3alleg5)</p> <p><i>[Unstable API]:</i> New API.</p>

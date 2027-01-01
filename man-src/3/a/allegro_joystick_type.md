---
title: "ALLEGRO_JOYSTICK_TYPE(3)"
name: "allegro_joystick_type"
section: "3"
letter: "a"
url: "/docs/linux/man/3-allegro_joystick_type/"
description: "ALLEGRO_JOYSTICK_TYPE – Allegro 5 API"
---

<p>ALLEGRO_JOYSTICK_TYPE – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
typedef enum ALLEGRO_JOYSTICK_TYPE
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<dl> 
<dt>•</dt> 
<dd>ALLEGRO_JOYSTICK_TYPE_UNKNOWN - unknown joystick type</dd> 
<dt>•</dt> 
<dd>ALLEGRO_JOYSTICK_TYPE_GAMEPAD - a gamepad. This buttons and sticks have semantics specified by ALLEGRO_GAMEPAD_BUTTON and ALLEGRO_GAMEPAD_STICK.</dd>
</dl> <h2>SINCE</h2>
<p>5.2.11</p> <h2>SEE ALSO</h2>
<p>al_set_joystick_mappings(3alleg5), ALLEGRO_GAMEPAD_BUTTON(3alleg5), ALLEGRO_GAMEPAD_STICK(3alleg5)</p> <p><i>[Unstable API]:</i> New API.</p>

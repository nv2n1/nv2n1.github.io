---
title: "ALLEGRO_GAMEPAD_STICK(3)"
name: "allegro_gamepad_stick"
section: "3"
letter: "a"
url: "/docs/linux/man/3-allegro_gamepad_stick/"
description: "ALLEGRO_GAMEPAD_STICK – Allegro 5 API"
---

<p>ALLEGRO_GAMEPAD_STICK – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
typedef enum ALLEGRO_GAMEPAD_STICK
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<dl> 
<dt>•</dt> 
<dd>ALLEGRO_GAMEPAD_STICK_DPAD - D-pad stick, it has the ALLEGRO_JOYFLAG_DIGITAL set. It has two axes.</dd> 
<dt>•</dt> 
<dd>ALLEGRO_GAMEPAD_STICK_LEFT_THUMB - Left thumb stick. It has two axes.</dd> 
<dt>•</dt> 
<dd>ALLEGRO_GAMEPAD_STICK_RIGHT_THUMB - Right thumb stick. It has two axes.</dd> 
<dt>•</dt> 
<dd>ALLEGRO_GAMEPAD_STICK_LEFT_TRIGGER - Left trigger. It has one axis, ranging from 0 to 1.</dd> 
<dt>•</dt> 
<dd>ALLEGRO_GAMEPAD_STICK_RIGHT_TRIGGER - Right trigger. It has one axis, ranging from 0 to 1.</dd>
</dl> <h2>SINCE</h2>
<p>5.2.11</p> <h2>SEE ALSO</h2>
<p>al_set_joystick_mappings(3alleg5), ALLEGRO_JOYSTICK_TYPE(3alleg5)</p> <p><i>[Unstable API]:</i> New API.</p>

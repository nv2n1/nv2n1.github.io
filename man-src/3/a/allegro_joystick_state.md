---
title: "ALLEGRO_JOYSTICK_STATE(3)"
name: "allegro_joystick_state"
section: "3"
letter: "a"
url: "/docs/linux/man/3-allegro_joystick_state/"
description: "ALLEGRO_JOYSTICK_STATE – Allegro 5 API"
---

<p>ALLEGRO_JOYSTICK_STATE – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
typedef struct ALLEGRO_JOYSTICK_STATE ALLEGRO_JOYSTICK_STATE;
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>This is a structure that is used to hold a “snapshot” of a joystick’s axes and buttons at a particular instant. All fields public and read-only.</p>
<dl> 
 
<dd> <pre>struct {
   float axis[num_axes];             // -1.0 to 1.0
} stick[num_sticks];
int button[num_buttons];             // 0 to 32767
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>al_get_joystick_state(3alleg5)</p>

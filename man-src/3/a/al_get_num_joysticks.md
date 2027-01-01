---
title: "al_get_num_joysticks(3)"
name: "al_get_num_joysticks"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_num_joysticks/"
description: "al_get_num_joysticks – Allegro 5 API"
---

<p>al_get_num_joysticks – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
int al_get_num_joysticks(void)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Return the number of joysticks currently on the system (or potentially on the system). This number can change after al_reconfigure_joysticks(3alleg5) is called, in order to support hotplugging.</p>
<p>Returns 0 if there is no joystick driver installed.</p> <h2>SEE ALSO</h2>
<p>al_get_joystick(3alleg5), al_get_joystick_active(3alleg5)</p>

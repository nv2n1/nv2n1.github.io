---
title: "al_get_mouse_state_axis(3)"
name: "al_get_mouse_state_axis"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_mouse_state_axis/"
description: "al_get_mouse_state_axis – Allegro 5 API"
---

<p>al_get_mouse_state_axis – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
int al_get_mouse_state_axis(const ALLEGRO_MOUSE_STATE *state, int axis)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Extract the mouse axis value from the saved state. The axes are numbered from 0, in this order: x-axis, y-axis, z-axis, w-axis.</p> <h2>SEE ALSO</h2>
<p>ALLEGRO_MOUSE_STATE(3alleg5), al_get_mouse_state(3alleg5), al_mouse_button_down(3alleg5)</p>

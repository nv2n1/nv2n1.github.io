---
title: "al_set_mouse_axis(3)"
name: "al_set_mouse_axis"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_set_mouse_axis/"
description: "al_set_mouse_axis – Allegro 5 API"
---

<p>al_set_mouse_axis – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_set_mouse_axis(int which, int value)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Set the given mouse axis to the given value.</p>
<p>The axis number must not be 0 or 1, which are the X and Y axes. Use al_set_mouse_xy(3alleg5) for that.</p>
<p>Returns true on success, false on failure.</p> <h2>SEE ALSO</h2>
<p>al_set_mouse_xy(3alleg5), al_set_mouse_z(3alleg5), al_set_mouse_w(3alleg5)</p>

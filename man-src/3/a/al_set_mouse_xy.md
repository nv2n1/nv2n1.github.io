---
title: "al_set_mouse_xy(3)"
name: "al_set_mouse_xy"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_set_mouse_xy/"
description: "al_set_mouse_xy – Allegro 5 API"
---

<p>al_set_mouse_xy – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_set_mouse_xy(ALLEGRO_DISPLAY *display, int x, int y)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Try to position the mouse at the given coordinates on the given display. The mouse movement resulting from a successful move will generate an ALLEGRO_EVENT_MOUSE_WARPED(3alleg5) event.</p>
<p>Returns true on success, false on failure.</p> <h2>SEE ALSO</h2>
<p>al_set_mouse_z(3alleg5), al_set_mouse_w(3alleg5)</p>

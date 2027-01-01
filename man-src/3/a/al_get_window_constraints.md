---
title: "al_get_window_constraints(3)"
name: "al_get_window_constraints"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_window_constraints/"
description: "al_get_window_constraints – Allegro 5 API"
---

<p>al_get_window_constraints – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_get_window_constraints(ALLEGRO_DISPLAY *display,
   int *min_w, int *min_h, int *max_w, int *max_h)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Gets the constraints for a non-fullscreen resizable display.</p> <h2>SINCE</h2>
<p>5.1.0</p> <h2>SEE ALSO</h2>
<p>al_set_window_constraints(3alleg5)</p>

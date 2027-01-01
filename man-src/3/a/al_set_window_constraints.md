---
title: "al_set_window_constraints(3)"
name: "al_set_window_constraints"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_set_window_constraints/"
description: "al_set_window_constraints – Allegro 5 API"
---

<p>al_set_window_constraints – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_set_window_constraints(ALLEGRO_DISPLAY *display,
   int min_w, int min_h, int max_w, int max_h)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Constrains a non-fullscreen resizable display. The constraints are a hint only, and are not necessarily respected by the window environment. A value of 0 for any of the parameters indicates no constraint for that parameter.</p>
<p>The constraints will be applied to a display only after the al_apply_window_constraints(3alleg5) function call.</p> <h2>SINCE</h2>
<p>5.1.0</p> <h2>SEE ALSO</h2>
<p>al_apply_window_constraints(3alleg5), al_get_window_constraints(3alleg5)</p>

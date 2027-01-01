---
title: "al_get_display_flags(3)"
name: "al_get_display_flags"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_display_flags/"
description: "al_get_display_flags – Allegro 5 API"
---

<p>al_get_display_flags – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
int al_get_display_flags(ALLEGRO_DISPLAY *display)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Gets the flags of the display.</p>
<p>In addition to the flags set for the display at creation time with al_set_new_display_flags(3alleg5) it can also have the ALLEGRO_MINIMIZED flag set, indicating that the window is currently minimized. This flag is very platform-dependent as even a minimized application may still render a preview version so normally you should not care whether it is minimized or not.</p> <h2>SEE ALSO</h2>
<p>al_set_new_display_flags(3alleg5), al_set_display_flag(3alleg5)</p>

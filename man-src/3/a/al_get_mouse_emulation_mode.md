---
title: "al_get_mouse_emulation_mode(3)"
name: "al_get_mouse_emulation_mode"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_mouse_emulation_mode/"
description: "al_get_mouse_emulation_mode – Allegro 5 API"
---

<p>al_get_mouse_emulation_mode – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
int al_get_mouse_emulation_mode(void)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns the kind of mouse emulation which the touch input subsystem is set to perform.</p> <h2>SINCE</h2>
<p>5.1.0</p> <p><i>[Unstable API]:</i> Seems of limited value, as touch input tends to have different semantics compared to mouse input.</p> <h2>SEE ALSO</h2>
<p>ALLEGRO_MOUSE_EMULATION_MODE(3alleg5), al_set_mouse_emulation_mode(3alleg5).</p>

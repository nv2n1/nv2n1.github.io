---
title: "al_set_joystick_mappings_f(3)"
name: "al_set_joystick_mappings_f"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_set_joystick_mappings_f/"
description: "al_set_joystick_mappings_f – Allegro 5 API"
---

<p>al_set_joystick_mappings_f – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_set_joystick_mappings_f(ALLEGRO_FILE *f)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Sets the joystick mappings from a file object. This can be called multiple times, adding to and overriding existing mappings. This uses the SDL version 2.0.16 format mappings. This can and typically should be called before calling al_install_joystick.</p> <h2>SINCE</h2>
<p>5.2.11</p> <h2>SEE ALSO</h2>
<p>al_set_joystick_mappings_f(3alleg5)</p> <p><i>[Unstable API]:</i> New API.</p>

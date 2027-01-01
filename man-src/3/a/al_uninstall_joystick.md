---
title: "al_uninstall_joystick(3)"
name: "al_uninstall_joystick"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_uninstall_joystick/"
description: "al_uninstall_joystick – Allegro 5 API"
---

<p>al_uninstall_joystick – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_uninstall_joystick(void)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Uninstalls the active joystick driver. All outstanding ALLEGRO_JOYSTICK(3alleg5) structures are invalidated. If no joystick driver was active, this function does nothing.</p>
<p>This function is automatically called when Allegro is shut down.</p> <h2>SEE ALSO</h2>
<p>al_install_joystick(3alleg5)</p>

---
title: "al_get_haptic_from_joystick(3)"
name: "al_get_haptic_from_joystick"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_haptic_from_joystick/"
description: "al_get_haptic_from_joystick – Allegro 5 API"
---

<p>al_get_haptic_from_joystick – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
ALLEGRO_HAPTIC *al_get_haptic_from_joystick(ALLEGRO_JOYSTICK *dev)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>If the joystick has haptic capabilities, returns the associated haptic device handle. Otherwise returns NULL. It’s necessary to call this again every time the joystick configuration changes, such as through hot plugging. In that case, the old haptic device must be released using al_release_haptic(3alleg5).</p> <h2>SINCE</h2>
<p>5.1.8</p> <p><i>[Unstable API]:</i> Perhaps could be simplified due to limited support for all the exposed features across all of the platforms. Awaiting feedback from users.</p>

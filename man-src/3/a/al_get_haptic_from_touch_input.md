---
title: "al_get_haptic_from_touch_input(3)"
name: "al_get_haptic_from_touch_input"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_haptic_from_touch_input/"
description: "al_get_haptic_from_touch_input – Allegro 5 API"
---

<p>al_get_haptic_from_touch_input – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
ALLEGRO_HAPTIC *al_get_haptic_from_touch_input(ALLEGRO_TOUCH_INPUT *dev)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>If the touch input device has haptic capabilities, returns the associated haptic device handle. Otherwise returns NULL.</p> <h2>SINCE</h2>
<p>5.1.8</p> <p><i>[Unstable API]:</i> Perhaps could be simplified due to limited support for all the exposed features across all of the platforms. Awaiting feedback from users.</p>

---
title: "al_is_display_haptic(3)"
name: "al_is_display_haptic"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_is_display_haptic/"
description: "al_is_display_haptic – Allegro 5 API"
---

<p>al_is_display_haptic – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_is_display_haptic(ALLEGRO_DISPLAY *dev)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns true if the display has haptic capabilities, false if not. This mainly concerns force feedback that shakes a hand held device, such as a phone or a tablet.</p> <h2>SINCE</h2>
<p>5.1.8</p> <p><i>[Unstable API]:</i> Perhaps could be simplified due to limited support for all the exposed features across all of the platforms. Awaiting feedback from users.</p>

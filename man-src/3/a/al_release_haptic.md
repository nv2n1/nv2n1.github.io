---
title: "al_release_haptic(3)"
name: "al_release_haptic"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_release_haptic/"
description: "al_release_haptic – Allegro 5 API"
---

<p>al_release_haptic – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_release_haptic(ALLEGRO_HAPTIC *haptic)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Releases the haptic device and its resources when it’s not needed anymore. Should also be used in case the joystick configuration changed, such as when a joystick is hot plugged. This function also automatically releases all haptic effects that are still uploaded to the device and that have not been released manually using al_release_haptic_effect(3alleg5).</p>
<p>Returns true on success or false if the haptic device couldn’t be released for any reason, such as NULL being passed, the device not being active or failure in the driver.</p> <h2>SINCE</h2>
<p>5.1.8</p> <p><i>[Unstable API]:</i> Perhaps could be simplified due to limited support for all the exposed features across all of the platforms. Awaiting feedback from users.</p>

---
title: "al_get_max_haptic_effects(3)"
name: "al_get_max_haptic_effects"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_max_haptic_effects/"
description: "al_get_max_haptic_effects – Allegro 5 API"
---

<p>al_get_max_haptic_effects – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
int al_get_max_haptic_effects(ALLEGRO_HAPTIC *hap)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns the maximum amount of haptic effects that can be uploaded to the device. This depends on the operating system, driver, platform and the device itself. This may return a value as low as 1.</p> <h2>SINCE</h2>
<p>5.1.8</p> <p><i>[Unstable API]:</i> Perhaps could be simplified due to limited support for all the exposed features across all of the platforms. Awaiting feedback from users.</p>

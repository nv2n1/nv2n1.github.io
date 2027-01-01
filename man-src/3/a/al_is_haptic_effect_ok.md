---
title: "al_is_haptic_effect_ok(3)"
name: "al_is_haptic_effect_ok"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_is_haptic_effect_ok/"
description: "al_is_haptic_effect_ok – Allegro 5 API"
---

<p>al_is_haptic_effect_ok – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_is_haptic_effect_ok(ALLEGRO_HAPTIC *hap, ALLEGRO_HAPTIC_EFFECT *effect)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns true if the haptic device can play the haptic effect as given, false if not. The haptic effect must have been filled in completely and correctly.</p> <h2>SINCE</h2>
<p>5.1.8</p> <p><i>[Unstable API]:</i> Perhaps could be simplified due to limited support for all the exposed features across all of the platforms. Awaiting feedback from users.</p>

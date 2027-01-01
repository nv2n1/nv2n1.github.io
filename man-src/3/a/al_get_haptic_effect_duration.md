---
title: "al_get_haptic_effect_duration(3)"
name: "al_get_haptic_effect_duration"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_haptic_effect_duration/"
description: "al_get_haptic_effect_duration – Allegro 5 API"
---

<p>al_get_haptic_effect_duration – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
double al_get_haptic_effect_duration(ALLEGRO_HAPTIC_EFFECT * effect)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns the estimated duration in seconds of a single loop of the given haptic effect. The effect’s effect.replay must have been filled in correctly before using this function.</p> <h2>SINCE</h2>
<p>5.1.9</p> <p><i>[Unstable API]:</i> Perhaps could be simplified due to limited support for all the exposed features across all of the platforms. Awaiting feedback from users.</p>

---
title: "al_upload_haptic_effect(3)"
name: "al_upload_haptic_effect"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_upload_haptic_effect/"
description: "al_upload_haptic_effect – Allegro 5 API"
---

<p>al_upload_haptic_effect – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_upload_haptic_effect(ALLEGRO_HAPTIC *hap,
   ALLEGRO_HAPTIC_EFFECT *effect, ALLEGRO_HAPTIC_EFFECT_ID *id)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Uploads the haptic effect to the device. The haptic effect must have been filled in completely and correctly. You must also pass in a pointer to a user allocated ALLEGRO_HAPTIC_EFFECT_ID(3alleg5). This id can be used to control playback of the effect. Returns true if the effect was successfully uploaded, false if not.</p>
<p>The function al_get_max_haptic_effects(3alleg5) returns how many effects can be uploaded to the device at the same time.</p>
<p>The same haptic effect can be uploaded several times, as long as care is taken to pass in a different ALLEGRO_HAPTIC_EFFECT_ID(3alleg5).</p> <h2>SINCE</h2>
<p>5.1.8</p> <p><i>[Unstable API]:</i> Perhaps could be simplified due to limited support for all the exposed features across all of the platforms. Awaiting feedback from users.</p>

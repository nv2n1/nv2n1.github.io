---
title: "al_is_haptic_effect_playing(3)"
name: "al_is_haptic_effect_playing"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_is_haptic_effect_playing/"
description: "al_is_haptic_effect_playing – Allegro 5 API"
---

<p>al_is_haptic_effect_playing – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_is_haptic_effect_playing(ALLEGRO_HAPTIC_EFFECT_ID *id)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns true if the haptic effect is currently playing. Returns false if the effect has been stopped or if it has already finished playing, or if it has not been played yet. The play_id must be a valid ALLEGRO_HAPTIC_EFFECT_ID(3alleg5) obtained from al_upload_haptic_effect(3alleg5), al_upload_and_play_haptic_effect(3alleg5) or al_rumble_haptic(3alleg5).</p> <h2>SINCE</h2>
<p>5.1.8</p> <p><i>[Unstable API]:</i> Perhaps could be simplified due to limited support for all the exposed features across all of the platforms. Awaiting feedback from users.</p>

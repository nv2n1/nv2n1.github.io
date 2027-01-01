---
title: "al_play_haptic_effect(3)"
name: "al_play_haptic_effect"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_play_haptic_effect/"
description: "al_play_haptic_effect – Allegro 5 API"
---

<p>al_play_haptic_effect – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_play_haptic_effect(ALLEGRO_HAPTIC_EFFECT_ID *id, int loop)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Plays back a previously uploaded haptic effect. The play_id must be a valid ALLEGRO_HAPTIC_EFFECT_ID(3alleg5) obtained from al_upload_haptic_effect(3alleg5), al_upload_and_play_haptic_effect(3alleg5) or al_rumble_haptic(3alleg5).</p>
<p>The haptic effect will be played back loop times in sequence. If loop is less than or equal to 1, then the effect will be played once only.</p>
<p>This function returns immediately and doesn’t wait for the playback to finish. It returns true if the playback was started successfully or false if not.</p> <h2>SINCE</h2>
<p>5.1.8</p> <p><i>[Unstable API]:</i> Perhaps could be simplified due to limited support for all the exposed features across all of the platforms. Awaiting feedback from users.</p>

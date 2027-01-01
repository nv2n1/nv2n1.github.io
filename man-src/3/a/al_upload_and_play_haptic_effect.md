---
title: "al_upload_and_play_haptic_effect(3)"
name: "al_upload_and_play_haptic_effect"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_upload_and_play_haptic_effect/"
description: "al_upload_and_play_haptic_effect – Allegro 5 API"
---

<p>al_upload_and_play_haptic_effect – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_upload_and_play_haptic_effect(ALLEGRO_HAPTIC *hap,
   ALLEGRO_HAPTIC_EFFECT *effect, ALLEGRO_HAPTIC_EFFECT_ID *id, int loop)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Uploads the haptic effect to the device and starts playback immediately. Returns true if the upload and playback were successful, false if either failed.</p>
<p>In case false is returned, the haptic effect will be automatically released as if al_release_haptic_effect(3alleg5) had been called, so there is no need to call it again manually in this case. However, if true is returned, it is necessary to call al_release_haptic_effect(3alleg5) when the effect isn’t needed anymore, to prevent the amount of available effects on the haptic devicefrom running out.</p> <h2>SINCE</h2>
<p>5.1.8</p> <p><i>[Unstable API]:</i> Perhaps could be simplified due to limited support for all the exposed features across all of the platforms. Awaiting feedback from users.</p> <h2>SEE ALSO</h2>
<p>al_upload_haptic_effect(3alleg5), al_play_haptic_effect(3alleg5)</p>

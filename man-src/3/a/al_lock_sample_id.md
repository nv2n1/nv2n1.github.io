---
title: "al_lock_sample_id(3)"
name: "al_lock_sample_id"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_lock_sample_id/"
description: "al_lock_sample_id – Allegro 5 API"
---

<p>al_lock_sample_id – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
ALLEGRO_SAMPLE_INSTANCE* al_lock_sample_id(ALLEGRO_SAMPLE_ID *spl_id)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Locks a ALLEGRO_SAMPLE_ID(3alleg5), returning the underlying ALLEGRO_SAMPLE_INSTANCE(3alleg5). This allows you to adjust the various properties of the instance (such as volume, pan, etc) while the sound is playing.</p>
<p>This function will return NULL if the sound corresponding to the id is no longer playing.</p>
<p>While locked, ALLEGRO_SAMPLE_ID will be unavailable to additional calls to al_play_sample(3alleg5), even if the sound stops while locked. To put the ALLEGRO_SAMPLE_ID back into the pool for reuse, make sure to call al_unlock_sample_id when you’re done with the instance.</p> <h2>SEE ALSO</h2>
<p>al_play_sample(3alleg5), al_unlock_sample_id(3alleg5)</p> <h2>SINCE</h2>
<p>5.2.3</p> <p><i>[Unstable API]:</i> New API.</p>

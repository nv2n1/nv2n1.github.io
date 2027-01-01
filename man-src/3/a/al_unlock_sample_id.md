---
title: "al_unlock_sample_id(3)"
name: "al_unlock_sample_id"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_unlock_sample_id/"
description: "al_unlock_sample_id – Allegro 5 API"
---

<p>al_unlock_sample_id – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
void al_unlock_sample_id(ALLEGRO_SAMPLE_ID *spl_id)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Unlocks a ALLEGRO_SAMPLE_ID(3alleg5), allowing future calls to al_play_sample(3alleg5) to reuse it if possible. Note that after the id is unlocked, the ALLEGRO_SAMPLE_INSTANCE(3alleg5) that was previously returned by al_lock_sample_id(3alleg5) will possibly be playing a different sound, so you should only use it after locking the id again.</p> <h2>SEE ALSO</h2>
<p>al_play_sample(3alleg5), al_lock_sample_id(3alleg5)</p> <h2>SINCE</h2>
<p>5.2.3</p> <p><i>[Unstable API]:</i> New API.</p>

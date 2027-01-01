---
title: "al_set_default_mixer(3)"
name: "al_set_default_mixer"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_set_default_mixer/"
description: "al_set_default_mixer – Allegro 5 API"
---

<p>al_set_default_mixer – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
bool al_set_default_mixer(ALLEGRO_MIXER *mixer)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Sets the default mixer. All samples started with al_play_sample(3alleg5) will be stopped and all sample instances returned by al_lock_sample_id(3alleg5) will be invalidated. If you are using your own mixer, this should be called before al_reserve_samples(3alleg5).</p>
<p>Returns true on success, false on error.</p> <h2>SEE ALSO</h2>
<p>al_reserve_samples(3alleg5), al_play_sample(3alleg5), al_get_default_mixer(3alleg5), al_restore_default_mixer(3alleg5)</p>

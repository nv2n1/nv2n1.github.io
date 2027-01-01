---
title: "al_get_default_mixer(3)"
name: "al_get_default_mixer"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_default_mixer/"
description: "al_get_default_mixer – Allegro 5 API"
---

<p>al_get_default_mixer – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
ALLEGRO_MIXER *al_get_default_mixer(void)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Return the default mixer, or NULL if one has not been set. Although different configurations of mixers and voices can be used, in most cases a single mixer attached to a voice is what you want. The default mixer is used by al_play_sample(3alleg5).</p> <h2>SEE ALSO</h2>
<p>al_reserve_samples(3alleg5), al_play_sample(3alleg5), al_set_default_mixer(3alleg5), al_restore_default_mixer(3alleg5)</p>

---
title: "al_restore_default_mixer(3)"
name: "al_restore_default_mixer"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_restore_default_mixer/"
description: "al_restore_default_mixer – Allegro 5 API"
---

<p>al_restore_default_mixer – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
bool al_restore_default_mixer(void)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Restores Allegro’s default mixer and attaches it to the default voice. If the default mixer hasn’t been created before, it will be created. If the default voice hasn’t been set via al_set_default_voice(3alleg5) or created before, it will also be created. All samples started with al_play_sample(3alleg5) will be stopped and all sample instances returned by al_lock_sample_id(3alleg5) will be invalidated.</p>
<p>Returns true on success, false on error.</p> <h2>SEE ALSO</h2>
<p>al_get_default_mixer(3alleg5), al_set_default_mixer(3alleg5), al_reserve_samples(3alleg5).</p>

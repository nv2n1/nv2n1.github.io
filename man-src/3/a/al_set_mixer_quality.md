---
title: "al_set_mixer_quality(3)"
name: "al_set_mixer_quality"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_set_mixer_quality/"
description: "al_set_mixer_quality – Allegro 5 API"
---

<p>al_set_mixer_quality – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
bool al_set_mixer_quality(ALLEGRO_MIXER *mixer, ALLEGRO_MIXER_QUALITY new_quality)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Set the mixer quality. This can only succeed if the mixer does not have anything attached to it.</p>
<p>Returns true on success, false on failure.</p> <h2>SEE ALSO</h2>
<p>ALLEGRO_MIXER_QUALITY(3alleg5), al_get_mixer_quality(3alleg5)</p>

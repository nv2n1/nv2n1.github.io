---
title: "al_set_mixer_gain(3)"
name: "al_set_mixer_gain"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_set_mixer_gain/"
description: "al_set_mixer_gain – Allegro 5 API"
---

<p>al_set_mixer_gain – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
bool al_set_mixer_gain(ALLEGRO_MIXER *mixer, float new_gain)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Set the mixer gain (amplification factor).</p>
<p>Returns true on success, false on failure.</p> <h2>SINCE</h2>
<p>5.0.6, 5.1.0</p> <h2>SEE ALSO</h2>
<p>al_get_mixer_gain(3alleg5)</p>

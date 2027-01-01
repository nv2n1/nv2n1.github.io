---
title: "al_get_sample_instance_playing(3)"
name: "al_get_sample_instance_playing"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_sample_instance_playing/"
description: "al_get_sample_instance_playing – Allegro 5 API"
---

<p>al_get_sample_instance_playing – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
bool al_get_sample_instance_playing(const ALLEGRO_SAMPLE_INSTANCE *spl)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Return true if the sample instance is in the playing state. This may be true even if the instance is not attached to anything.</p> <h2>SEE ALSO</h2>
<p>al_set_sample_instance_playing(3alleg5)</p>

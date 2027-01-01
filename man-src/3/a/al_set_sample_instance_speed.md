---
title: "al_set_sample_instance_speed(3)"
name: "al_set_sample_instance_speed"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_set_sample_instance_speed/"
description: "al_set_sample_instance_speed – Allegro 5 API"
---

<p>al_set_sample_instance_speed – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
bool al_set_sample_instance_speed(ALLEGRO_SAMPLE_INSTANCE *spl, float val)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Set the relative playback speed of the sample instance. 1.0 means normal speed.</p>
<p>Return true on success, false on failure. Will fail if the sample instance is attached directly to a voice.</p> <h2>SEE ALSO</h2>
<p>al_get_sample_instance_speed(3alleg5)</p>

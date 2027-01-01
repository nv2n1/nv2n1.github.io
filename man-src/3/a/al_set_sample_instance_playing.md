---
title: "al_set_sample_instance_playing(3)"
name: "al_set_sample_instance_playing"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_set_sample_instance_playing/"
description: "al_set_sample_instance_playing – Allegro 5 API"
---

<p>al_set_sample_instance_playing – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
bool al_set_sample_instance_playing(ALLEGRO_SAMPLE_INSTANCE *spl, bool val)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Change whether the sample instance is playing.</p>
<p>The instance does not need to be attached to anything (since: 5.1.8).</p>
<p>Returns true on success, false on failure.</p> <h2>SEE ALSO</h2>
<p>al_get_sample_instance_playing(3alleg5)</p>

---
title: "al_detach_sample_instance(3)"
name: "al_detach_sample_instance"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_detach_sample_instance/"
description: "al_detach_sample_instance – Allegro 5 API"
---

<p>al_detach_sample_instance – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
bool al_detach_sample_instance(ALLEGRO_SAMPLE_INSTANCE *spl)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Detach the sample instance from whatever it’s attached to, if anything.</p>
<p>Returns true on success.</p> <h2>SEE ALSO</h2>
<p>al_attach_sample_instance_to_mixer(3alleg5), al_attach_sample_instance_to_voice(3alleg5), al_get_sample_instance_attached(3alleg5)</p>

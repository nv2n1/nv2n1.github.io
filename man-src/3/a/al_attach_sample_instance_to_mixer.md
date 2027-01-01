---
title: "al_attach_sample_instance_to_mixer(3)"
name: "al_attach_sample_instance_to_mixer"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_attach_sample_instance_to_mixer/"
description: "al_attach_sample_instance_to_mixer – Allegro 5 API"
---

<p>al_attach_sample_instance_to_mixer – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
bool al_attach_sample_instance_to_mixer(ALLEGRO_SAMPLE_INSTANCE *spl,
   ALLEGRO_MIXER *mixer)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Attach a sample instance to a mixer. The instance must not already be attached to anything.</p>
<p>Returns true on success, false on failure.</p> <h2>SEE ALSO</h2>
<p>al_detach_sample_instance(3alleg5).</p>

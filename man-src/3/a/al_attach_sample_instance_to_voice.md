---
title: "al_attach_sample_instance_to_voice(3)"
name: "al_attach_sample_instance_to_voice"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_attach_sample_instance_to_voice/"
description: "al_attach_sample_instance_to_voice – Allegro 5 API"
---

<p>al_attach_sample_instance_to_voice – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
bool al_attach_sample_instance_to_voice(ALLEGRO_SAMPLE_INSTANCE *spl,
   ALLEGRO_VOICE *voice)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Attaches a sample instance to a voice, and allows it to play. The instance’s gain and loop mode will be ignored, and it must have the same frequency, channel configuration and depth (including signed-ness) as the voice. This function may fail if the selected driver doesn’t support preloading sample data.</p>
<p>At this time, we don’t recommend attaching sample instances directly to voices. Use a mixer inbetween.</p>
<p>Returns true on success, false on failure.</p> <h2>SEE ALSO</h2>
<p>al_detach_voice(3alleg5), al_voice_has_attachments(3alleg5)</p>

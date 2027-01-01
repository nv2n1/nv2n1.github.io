---
title: "al_set_sample_instance_pan(3)"
name: "al_set_sample_instance_pan"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_set_sample_instance_pan/"
description: "al_set_sample_instance_pan – Allegro 5 API"
---

<p>al_set_sample_instance_pan – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
bool al_set_sample_instance_pan(ALLEGRO_SAMPLE_INSTANCE *spl, float val)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Set the pan value on a sample instance. A value of -1.0 means to play the sample only through the left speaker; +1.0 means only through the right speaker; 0.0 means the sample is centre balanced. A special value ALLEGRO_AUDIO_PAN_NONE(3alleg5) disables panning and plays the sample at its original level. This will be louder than a pan value of 0.0.</p> <p>Note: panning samples with more than two channels doesn’t work yet.</p> <p>Returns true on success, false on failure. Will fail if the sample instance is attached directly to a voice.</p> <h2>SEE ALSO</h2>
<p>al_get_sample_instance_pan(3alleg5), ALLEGRO_AUDIO_PAN_NONE(3alleg5)</p>

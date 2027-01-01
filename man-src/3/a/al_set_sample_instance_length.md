---
title: "al_set_sample_instance_length(3)"
name: "al_set_sample_instance_length"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_set_sample_instance_length/"
description: "al_set_sample_instance_length – Allegro 5 API"
---

<p>al_set_sample_instance_length – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
bool al_set_sample_instance_length(ALLEGRO_SAMPLE_INSTANCE *spl,
   unsigned int val)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Set the length of the sample instance in sample values. This can be used to play only parts of the underlying sample. Be careful not to exceed the actual length of the sample data, though.</p>
<p>Return true on success, false on failure. Will fail if the sample instance is currently playing.</p> <h2>SEE ALSO</h2>
<p>al_get_sample_instance_length(3alleg5)</p>

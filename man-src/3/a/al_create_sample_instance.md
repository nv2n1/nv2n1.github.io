---
title: "al_create_sample_instance(3)"
name: "al_create_sample_instance"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_create_sample_instance/"
description: "al_create_sample_instance – Allegro 5 API"
---

<p>al_create_sample_instance – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
ALLEGRO_SAMPLE_INSTANCE *al_create_sample_instance(ALLEGRO_SAMPLE *sample_data)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Creates a sample instance, using the supplied sample data. The instance must be attached to a mixer (or voice) in order to actually produce output.</p>
<p>The argument may be NULL. You can then set the sample data later with al_set_sample(3alleg5).</p> <h2>SEE ALSO</h2>
<p>al_destroy_sample_instance(3alleg5)</p>

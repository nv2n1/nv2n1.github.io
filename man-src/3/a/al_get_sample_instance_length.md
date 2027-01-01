---
title: "al_get_sample_instance_length(3)"
name: "al_get_sample_instance_length"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_sample_instance_length/"
description: "al_get_sample_instance_length – Allegro 5 API"
---

<p>al_get_sample_instance_length – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
unsigned int al_get_sample_instance_length(const ALLEGRO_SAMPLE_INSTANCE *spl)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Return the length of the sample instance in sample values. This property may differ from the length of the instance’s sample data.</p> <h2>SEE ALSO</h2>
<p>al_set_sample_instance_length(3alleg5), al_get_sample_instance_time(3alleg5)</p>

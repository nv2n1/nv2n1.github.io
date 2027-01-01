---
title: "al_destroy_sample_instance(3)"
name: "al_destroy_sample_instance"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_destroy_sample_instance/"
description: "al_destroy_sample_instance – Allegro 5 API"
---

<p>al_destroy_sample_instance – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
void al_destroy_sample_instance(ALLEGRO_SAMPLE_INSTANCE *spl)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Detaches the sample instance from anything it may be attached to and frees it (the sample data, i.e. its ALLEGRO_SAMPLE, is <i>not</i> freed!).</p> <h2>SEE ALSO</h2>
<p>al_create_sample_instance(3alleg5)</p>

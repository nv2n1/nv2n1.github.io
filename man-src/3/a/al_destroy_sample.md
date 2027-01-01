---
title: "al_destroy_sample(3)"
name: "al_destroy_sample"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_destroy_sample/"
description: "al_destroy_sample – Allegro 5 API"
---

<p>al_destroy_sample – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
void al_destroy_sample(ALLEGRO_SAMPLE *spl)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Free the sample data structure. If it was created with the free_buf parameter set to true, then the buffer will be freed with al_free(3alleg5).</p>
<p>This function will stop any sample instances which may be playing the buffer referenced by the ALLEGRO_SAMPLE(3alleg5).</p> <h2>SEE ALSO</h2>
<p>al_destroy_sample_instance(3alleg5), al_stop_sample(3alleg5), al_stop_samples(3alleg5)</p>

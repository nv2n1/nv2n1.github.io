---
title: "al_get_sample(3)"
name: "al_get_sample"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_sample/"
description: "al_get_sample – Allegro 5 API"
---

<p>al_get_sample – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
ALLEGRO_SAMPLE *al_get_sample(ALLEGRO_SAMPLE_INSTANCE *spl)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Return the sample data that the sample instance plays.</p>
<p>Note this returns a pointer to an internal structure, <i>not</i> the ALLEGRO_SAMPLE(3alleg5) that you may have passed to al_set_sample(3alleg5). However, the sample buffer of the returned ALLEGRO_SAMPLE will be the same as the one that was used to create the sample (passed to al_create_sample(3alleg5)). You can use al_get_sample_data(3alleg5) on the return value to retrieve and compare it.</p> <h2>SEE ALSO</h2>
<p>al_set_sample(3alleg5)</p>

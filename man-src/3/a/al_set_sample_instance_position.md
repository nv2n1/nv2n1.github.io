---
title: "al_set_sample_instance_position(3)"
name: "al_set_sample_instance_position"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_set_sample_instance_position/"
description: "al_set_sample_instance_position – Allegro 5 API"
---

<p>al_set_sample_instance_position – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
bool al_set_sample_instance_position(ALLEGRO_SAMPLE_INSTANCE *spl,
   unsigned int val)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Set the playback position of a sample instance.</p>
<p>Returns true on success, false on failure.</p> <h2>SEE ALSO</h2>
<p>al_get_sample_instance_position(3alleg5)</p>

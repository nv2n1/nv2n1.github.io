---
title: "al_destroy_voice(3)"
name: "al_destroy_voice"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_destroy_voice/"
description: "al_destroy_voice – Allegro 5 API"
---

<p>al_destroy_voice – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
void al_destroy_voice(ALLEGRO_VOICE *voice)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Destroys the voice and deallocates it from the digital driver. Does nothing if the voice is NULL.</p> <h2>SEE ALSO</h2>
<p>al_create_voice(3alleg5)</p>

---
title: "al_get_voice_position(3)"
name: "al_get_voice_position"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_voice_position/"
description: "al_get_voice_position – Allegro 5 API"
---

<p>al_get_voice_position – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
unsigned int al_get_voice_position(const ALLEGRO_VOICE *voice)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>When the voice has a non-streaming object attached to it, e.g. a sample, returns the voice’s current sample position. Otherwise, returns zero.</p> <h2>SEE ALSO</h2>
<p>al_set_voice_position(3alleg5).</p>

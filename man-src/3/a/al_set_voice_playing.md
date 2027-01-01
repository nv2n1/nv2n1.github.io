---
title: "al_set_voice_playing(3)"
name: "al_set_voice_playing"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_set_voice_playing/"
description: "al_set_voice_playing – Allegro 5 API"
---

<p>al_set_voice_playing – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
bool al_set_voice_playing(ALLEGRO_VOICE *voice, bool val)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Change whether a voice is playing or not. This can only work if the voice has a non-streaming object attached to it, e.g. a sample instance. On success the voice’s current sample position is reset.</p>
<p>Returns true on success, false on failure.</p> <h2>SEE ALSO</h2>
<p>al_get_voice_playing(3alleg5)</p>

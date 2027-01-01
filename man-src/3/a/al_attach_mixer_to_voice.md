---
title: "al_attach_mixer_to_voice(3)"
name: "al_attach_mixer_to_voice"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_attach_mixer_to_voice/"
description: "al_attach_mixer_to_voice – Allegro 5 API"
---

<p>al_attach_mixer_to_voice – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
bool al_attach_mixer_to_voice(ALLEGRO_MIXER *mixer, ALLEGRO_VOICE *voice)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Attaches a mixer to a voice. It must have the same frequency and channel configuration, but the depth may be different.</p>
<p>Returns true on success, false on failure.</p> <h2>SEE ALSO</h2>
<p>al_detach_voice(3alleg5), al_voice_has_attachments(3alleg5)</p>

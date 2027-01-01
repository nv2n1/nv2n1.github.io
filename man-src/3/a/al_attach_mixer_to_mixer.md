---
title: "al_attach_mixer_to_mixer(3)"
name: "al_attach_mixer_to_mixer"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_attach_mixer_to_mixer/"
description: "al_attach_mixer_to_mixer – Allegro 5 API"
---

<p>al_attach_mixer_to_mixer – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
bool al_attach_mixer_to_mixer(ALLEGRO_MIXER *stream, ALLEGRO_MIXER *mixer)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Attaches the mixer passed as the first argument onto the mixer passed as the second argument. The first mixer (that is going to be attached) must not already be attached to anything. Both mixers must use the same frequency, audio depth and channel configuration.</p>
<p>Returns true on success, false on error.</p>
<p>It is invalid to attach a mixer to itself.</p> <h2>SEE ALSO</h2>
<p>al_detach_mixer(3alleg5).</p>

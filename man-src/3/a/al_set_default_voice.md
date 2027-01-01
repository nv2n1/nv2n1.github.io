---
title: "al_set_default_voice(3)"
name: "al_set_default_voice"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_set_default_voice/"
description: "al_set_default_voice – Allegro 5 API"
---

<p>al_set_default_voice – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
void al_set_default_voice(ALLEGRO_VOICE *voice)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>You can call this before calling al_restore_default_mixer to provide the voice which should be used. Any previous voice will be destroyed. You can also pass NULL to destroy the current default voice.</p> <h2>SINCE</h2>
<p>5.1.13</p> <h2>SEE ALSO</h2>
<p>al_get_default_mixer(3alleg5)</p>

---
title: "al_set_mixer_postprocess_callback(3)"
name: "al_set_mixer_postprocess_callback"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_set_mixer_postprocess_callback/"
description: "al_set_mixer_postprocess_callback – Allegro 5 API"
---

<p>al_set_mixer_postprocess_callback – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
bool al_set_mixer_postprocess_callback(ALLEGRO_MIXER *mixer,
   void (*pp_callback)(void *buf, unsigned int samples, void *data),
   void *pp_callback_userdata)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Sets a post-processing filter function that’s called after the attached streams have been mixed. The buffer’s format will be whatever the mixer was created with. The sample count and user-data pointer is also passed.</p> <p><i>Note:</i> The callback is called from a dedicated audio thread.</p>

---
title: "al_destroy_audio_recorder(3)"
name: "al_destroy_audio_recorder"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_destroy_audio_recorder/"
description: "al_destroy_audio_recorder – Allegro 5 API"
---

<p>al_destroy_audio_recorder – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
void al_destroy_audio_recorder(ALLEGRO_AUDIO_RECORDER *r)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Destroys the audio recorder and frees all resources associated with it. It is safe to destroy a recorder that is recording.</p>
<p>You may receive events after the recorder has been destroyed. They must be ignored, as the fragment buffer will no longer be valid.</p> <h2>SINCE</h2>
<p>5.1.1</p> <p><i>[Unstable API]:</i> The API may need a slight redesign.</p>

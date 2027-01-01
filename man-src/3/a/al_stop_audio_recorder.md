---
title: "al_stop_audio_recorder(3)"
name: "al_stop_audio_recorder"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_stop_audio_recorder/"
description: "al_stop_audio_recorder – Allegro 5 API"
---

<p>al_stop_audio_recorder – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
void al_stop_audio_recorder(ALLEGRO_AUDIO_RECORDER *r)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Stop capturing audio data. Note that the audio recorder is still active and consuming resources, so if you are finished recording you should destroy it with al_destroy_audio_recorder(3alleg5).</p>
<p>You may still receive a few events after you call this function as the device flushes the buffer.</p>
<p>If you restart the recorder, it will begin recording at the beginning of the next fragment buffer.</p> <h2>SINCE</h2>
<p>5.1.1</p> <p><i>[Unstable API]:</i> The API may need a slight redesign.</p>

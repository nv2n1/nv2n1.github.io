---
title: "al_create_voice(3)"
name: "al_create_voice"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_create_voice/"
description: "al_create_voice – Allegro 5 API"
---

<p>al_create_voice – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
ALLEGRO_VOICE *al_create_voice(unsigned int freq,
   ALLEGRO_AUDIO_DEPTH depth, ALLEGRO_CHANNEL_CONF chan_conf)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Creates a voice structure and allocates a voice from the digital sound driver. The passed frequency (in Hz), sample format and channel configuration are used as a hint to what kind of data will be sent to the voice. However, the underlying sound driver is free to use non-matching values. For example, it may be the native format of the sound hardware.</p>
<p>If a mixer is attached to the voice, the mixer will handle the conversion of all its input streams to the voice format and care does not have to be taken for this. However if you access the voice directly, make sure to not rely on the parameters passed to this function, but instead query the returned voice for the actual settings.</p>
<p>Reasonable default arguments are:</p>
<dl> 
 
<dd> <pre>al_create_voice(44100, ALLEGRO_AUDIO_DEPTH_INT16, ALLEGRO_CHANNEL_CONF_2)
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>al_destroy_voice(3alleg5)</p>

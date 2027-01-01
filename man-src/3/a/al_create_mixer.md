---
title: "al_create_mixer(3)"
name: "al_create_mixer"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_create_mixer/"
description: "al_create_mixer – Allegro 5 API"
---

<p>al_create_mixer – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
ALLEGRO_MIXER *al_create_mixer(unsigned int freq,
   ALLEGRO_AUDIO_DEPTH depth, ALLEGRO_CHANNEL_CONF chan_conf)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Creates a mixer to attach sample instances, audio streams, or other mixers to. It will mix into a buffer at the requested frequency (in Hz) and channel count.</p>
<p>The only supported audio depths are ALLEGRO_AUDIO_DEPTH_FLOAT32 and ALLEGRO_AUDIO_DEPTH_INT16 (not yet complete).</p>
<p>To actually produce any output, the mixer will have to be attached to a voice using al_attach_mixer_to_voice(3alleg5).</p>
<p>Reasonable default arguments are:</p>
<dl> 
 
<dd> <pre>al_create_mixer(44100, ALLEGRO_AUDIO_DEPTH_FLOAT32, ALLEGRO_CHANNEL_CONF_2)
    </pre> </dd>
</dl>
<p>Returns true on success, false on error.</p> <h2>SEE ALSO</h2>
<p>al_destroy_mixer(3alleg5), ALLEGRO_AUDIO_DEPTH(3alleg5), ALLEGRO_CHANNEL_CONF(3alleg5)</p>

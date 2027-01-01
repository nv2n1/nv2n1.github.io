---
title: "al_fill_silence(3)"
name: "al_fill_silence"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_fill_silence/"
description: "al_fill_silence – Allegro 5 API"
---

<p>al_fill_silence – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
void al_fill_silence(void *buf, unsigned int samples,
   ALLEGRO_AUDIO_DEPTH depth, ALLEGRO_CHANNEL_CONF chan_conf)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Fill a buffer with silence, for the given format and channel configuration. The buffer must have enough space for the given number of samples, and be properly aligned.</p> <h2>SINCE</h2>
<p>5.1.8</p>

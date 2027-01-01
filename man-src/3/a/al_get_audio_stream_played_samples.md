---
title: "al_get_audio_stream_played_samples(3)"
name: "al_get_audio_stream_played_samples"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_audio_stream_played_samples/"
description: "al_get_audio_stream_played_samples – Allegro 5 API"
---

<p>al_get_audio_stream_played_samples – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
uint64_t al_get_audio_stream_played_samples(const ALLEGRO_AUDIO_STREAM *stream)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Get the number of samples consumed by the parent since the audio stream was started.</p> <h2>SINCE</h2>
<p>5.1.8</p>

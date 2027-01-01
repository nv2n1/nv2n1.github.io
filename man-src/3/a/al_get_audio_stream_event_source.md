---
title: "al_get_audio_stream_event_source(3)"
name: "al_get_audio_stream_event_source"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_audio_stream_event_source/"
description: "al_get_audio_stream_event_source – Allegro 5 API"
---

<p>al_get_audio_stream_event_source – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
ALLEGRO_EVENT_SOURCE *al_get_audio_stream_event_source(
   ALLEGRO_AUDIO_STREAM *stream)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Retrieve the associated event source.</p>
<p>See al_get_audio_stream_fragment(3alleg5) for a description of the ALLEGRO_EVENT_AUDIO_STREAM_FRAGMENT(3alleg5) event that audio streams emit.</p>

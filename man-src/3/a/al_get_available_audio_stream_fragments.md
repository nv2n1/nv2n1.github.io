---
title: "al_get_available_audio_stream_fragments(3)"
name: "al_get_available_audio_stream_fragments"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_available_audio_stream_fragments/"
description: "al_get_available_audio_stream_fragments – Allegro 5 API"
---

<p>al_get_available_audio_stream_fragments – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
unsigned int al_get_available_audio_stream_fragments(
   const ALLEGRO_AUDIO_STREAM *stream)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns the number of available fragments in the stream, that is, fragments which are not currently filled with data for playback.</p> <h2>SEE ALSO</h2>
<p>al_get_audio_stream_fragment(3alleg5), al_get_audio_stream_fragments(3alleg5)</p>

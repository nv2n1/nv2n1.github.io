---
title: "al_set_audio_stream_fragment(3)"
name: "al_set_audio_stream_fragment"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_set_audio_stream_fragment/"
description: "al_set_audio_stream_fragment – Allegro 5 API"
---

<p>al_set_audio_stream_fragment – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
bool al_set_audio_stream_fragment(ALLEGRO_AUDIO_STREAM *stream, void *val)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>This function needs to be called for every successful call of al_get_audio_stream_fragment(3alleg5) to indicate that the buffer (pointed to by val) is filled with new data.</p> <h2>SEE ALSO</h2>
<p>al_get_audio_stream_fragment(3alleg5)</p>

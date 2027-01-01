---
title: "al_register_audio_stream_loader_f(3)"
name: "al_register_audio_stream_loader_f"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_register_audio_stream_loader_f/"
description: "al_register_audio_stream_loader_f – Allegro 5 API"
---

<p>al_register_audio_stream_loader_f – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
bool al_register_audio_stream_loader_f(const char *ext,
   ALLEGRO_AUDIO_STREAM *(*stream_loader)(ALLEGRO_FILE* fp,
      size_t buffer_count, unsigned int samples))
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Register a handler for al_load_audio_stream_f(3alleg5) and al_play_audio_stream_f(3alleg5). The given function will be used to open streams from files with the given extension.</p>
<p>The extension should include the leading dot (`.') character. It will be matched case-insensitively.</p>
<p>The stream_loader argument may be NULL to unregister an entry.</p>
<p>Returns true on success, false on error. Returns false if unregistering an entry that doesn’t exist.</p> <h2>SEE ALSO</h2>
<p>al_register_audio_stream_loader(3alleg5)</p>

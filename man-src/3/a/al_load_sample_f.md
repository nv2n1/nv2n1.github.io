---
title: "al_load_sample_f(3)"
name: "al_load_sample_f"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_load_sample_f/"
description: "al_load_sample_f – Allegro 5 API"
---

<p>al_load_sample_f – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
ALLEGRO_SAMPLE *al_load_sample_f(ALLEGRO_FILE* fp, const char *ident)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Loads an audio file from an ALLEGRO_FILE(3alleg5) stream into an ALLEGRO_SAMPLE(3alleg5). The file type is determined by the passed `ident' parameter, which is a file name extension including the leading dot.</p>
<p>Note that this stores the entire file in memory at once, which may be time consuming. To read the file as it is needed, use al_load_audio_stream_f(3alleg5) or al_play_audio_stream_f(3alleg5).</p>
<p>Returns the sample on success, NULL on failure. The file remains open afterwards.</p> <p><i>Note:</i> the allegro_audio library does not support any audio file formats by default. You must use the allegro_acodec addon, or register your own format handler.</p> <h2>SEE ALSO</h2>
<p>al_register_sample_loader_f(3alleg5), al_init_acodec_addon(3alleg5)</p>

---
title: "al_init_acodec_addon(3)"
name: "al_init_acodec_addon"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_init_acodec_addon/"
description: "al_init_acodec_addon – Allegro 5 API"
---

<p>al_init_acodec_addon – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_acodec.h&gt;
bool al_init_acodec_addon(void)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>This function registers all the known audio file type handlers for al_load_sample(3alleg5), al_save_sample(3alleg5), al_load_audio_stream(3alleg5), etc.</p>
<p>Depending on what libraries are available, the full set of recognised extensions is: .wav, .flac, .ogg, .opus, .it, .mod, .s3m, .xm, .voc.</p>
<p><i>Limitations:</i></p>
<dl> 
<dt>•</dt> 
<dd>Saving is only supported for wav files.</dd> 
<dt>•</dt> 
<dd>The wav file loader currently only supports 8/16 bit little endian PCM files. 16 bits are used when saving wav files. Use flac files if more precision is required.</dd> 
<dt>•</dt> 
<dd>Module files (.it, .mod, .s3m, .xm) are often composed with streaming in mind, and sometimes cannot be easily rendered into a finite length sample. Therefore they cannot be loaded with al_load_sample(3alleg5)/al_load_sample_f(3alleg5) and must be streamed with al_load_audio_stream(3alleg5) or al_load_audio_stream_f(3alleg5).</dd> 
<dt>•</dt> 
<dd>.voc file streaming is unimplemented.</dd>
</dl>
<p>Return true on success.</p>

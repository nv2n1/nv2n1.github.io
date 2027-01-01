---
title: "al_save_sample(3)"
name: "al_save_sample"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_save_sample/"
description: "al_save_sample – Allegro 5 API"
---

<p>al_save_sample – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
bool al_save_sample(const char *filename, ALLEGRO_SAMPLE *spl)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Writes a sample into a file. Currently, wav is the only supported format, and the extension must be “.wav”.</p>
<p>Returns true on success, false on error.</p> <p><i>Note:</i> the allegro_audio library does not support any audio file formats by default. You must use the allegro_acodec addon, or register your own format handler.</p> <h2>SEE ALSO</h2>
<p>al_save_sample_f(3alleg5), al_register_sample_saver(3alleg5), al_init_acodec_addon(3alleg5)</p>

---
title: "al_identify_sample_f(3)"
name: "al_identify_sample_f"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_identify_sample_f/"
description: "al_identify_sample_f – Allegro 5 API"
---

<p>al_identify_sample_f – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
char const *al_identify_sample_f(ALLEGRO_FILE *fp)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Tries to guess the audio file type of the open ALLEGRO_FILE by reading the first few bytes. By default Allegro cannot recognize any file types, but calling al_init_acodec_addon(3alleg5) will add detection of the types it can read. You can also use al_register_sample_identifier(3alleg5) to add identification for custom file types.</p>
<p>Returns a pointer to a static string with a file extension for the type, including the leading dot. For example “.wav” or “.ogg”. Returns NULL if the audio type cannot be determined.</p> <h2>SINCE</h2>
<p>5.2.8</p> <h2>SEE ALSO</h2>
<p>al_init_acodec_addon(3alleg5), al_identify_sample(3alleg5), al_register_sample_identifier(3alleg5)</p>

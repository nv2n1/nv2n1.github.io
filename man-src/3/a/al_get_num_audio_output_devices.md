---
title: "al_get_num_audio_output_devices(3)"
name: "al_get_num_audio_output_devices"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_num_audio_output_devices/"
description: "al_get_num_audio_output_devices – Allegro 5 API"
---

<p>al_get_num_audio_output_devices – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
int al_get_num_audio_output_devices()
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Get the number of available audio output devices on the system.</p> <h2>SINCE</h2>
<p>5.2.8</p>
<p>return -1 for unsupported drivers.</p>

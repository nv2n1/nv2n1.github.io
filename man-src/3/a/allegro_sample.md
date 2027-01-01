---
title: "ALLEGRO_SAMPLE(3)"
name: "allegro_sample"
section: "3"
letter: "a"
url: "/docs/linux/man/3-allegro_sample/"
description: "ALLEGRO_SAMPLE – Allegro 5 API"
---

<p>ALLEGRO_SAMPLE – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
typedef struct ALLEGRO_SAMPLE ALLEGRO_SAMPLE;
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>An ALLEGRO_SAMPLE object stores the data necessary for playing pre-defined digital audio. It holds a user-specified PCM data buffer and information about its format (data length, depth, frequency, channel configuration). You can have the same ALLEGRO_SAMPLE playing multiple times simultaneously.</p> <h2>SEE ALSO</h2>
<p>ALLEGRO_SAMPLE_INSTANCE(3alleg5)</p>

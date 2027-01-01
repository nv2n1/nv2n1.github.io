---
title: "ALLEGRO_MIXER(3)"
name: "allegro_mixer"
section: "3"
letter: "a"
url: "/docs/linux/man/3-allegro_mixer/"
description: "ALLEGRO_MIXER – Allegro 5 API"
---

<p>ALLEGRO_MIXER – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
typedef struct ALLEGRO_MIXER ALLEGRO_MIXER;
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>A mixer mixes together attached streams into a single buffer. In the process, it converts channel configurations, sample frequencies and audio depths of the attached sample instances and audio streams accordingly. You can control the quality of this conversion using ALLEGRO_MIXER_QUALITY.</p>
<p>When going from mono to stereo (and above), the mixer reduces the volume of both channels by sqrt(2). When going from stereo (and above) to mono, the mixer reduces the volume of the left and right channels by sqrt(2) before adding them to the center channel (if present).</p>

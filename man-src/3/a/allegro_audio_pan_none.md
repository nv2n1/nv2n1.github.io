---
title: "ALLEGRO_AUDIO_PAN_NONE(3)"
name: "allegro_audio_pan_none"
section: "3"
letter: "a"
url: "/docs/linux/man/3-allegro_audio_pan_none/"
description: "ALLEGRO_AUDIO_PAN_NONE – Allegro 5 API"
---

<p>ALLEGRO_AUDIO_PAN_NONE – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
#define ALLEGRO_AUDIO_PAN_NONE      (-1000.0f)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>A special value for the pan property of sample instances and audio streams. Use this value to disable panning on sample instances and audio streams, and play them without attentuation implied by panning support.</p>
<p>ALLEGRO_AUDIO_PAN_NONE is different from a pan value of 0.0 (centered) because, when panning is enabled, we try to maintain a constant sound power level as a sample is panned from left to right. A sound coming out of one speaker should sound as loud as it does when split over two speakers. As a consequence, a sample with pan value 0.0 will be 3 dB softer than the original level.</p>
<p>(Please correct us if this is wrong.)</p>

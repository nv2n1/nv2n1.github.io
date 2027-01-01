---
title: "ALLEGRO_SAMPLE_INSTANCE(3)"
name: "allegro_sample_instance"
section: "3"
letter: "a"
url: "/docs/linux/man/3-allegro_sample_instance/"
description: "ALLEGRO_SAMPLE_INSTANCE – Allegro 5 API"
---

<p>ALLEGRO_SAMPLE_INSTANCE – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
typedef struct ALLEGRO_SAMPLE_INSTANCE ALLEGRO_SAMPLE_INSTANCE;
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>An ALLEGRO_SAMPLE_INSTANCE object represents a playable instance of a predefined sound effect. It holds information about how the effect should be played: These playback parameters consist of the looping mode, loop start/end points, playing position, speed, gain, pan and the playmode. Whether a sample instance is currently playing or paused is also one of its properties.</p>
<p>An instance uses the data from an ALLEGRO_SAMPLE(3alleg5) object. Multiple instances may be created from the same ALLEGRO_SAMPLE. An ALLEGRO_SAMPLE must not be destroyed while there are instances which reference it.</p>
<p>To actually produce audio output, an ALLEGRO_SAMPLE_INSTANCE must be attached to an ALLEGRO_MIXER(3alleg5) which eventually reaches an ALLEGRO_VOICE(3alleg5) object.</p> <h2>SEE ALSO</h2>
<p>ALLEGRO_SAMPLE(3alleg5)</p>

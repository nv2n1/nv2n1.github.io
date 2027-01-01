---
title: "ALLEGRO_SAMPLE_ID(3)"
name: "allegro_sample_id"
section: "3"
letter: "a"
url: "/docs/linux/man/3-allegro_sample_id/"
description: "ALLEGRO_SAMPLE_ID – Allegro 5 API"
---

<p>ALLEGRO_SAMPLE_ID – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
typedef struct ALLEGRO_SAMPLE_ID ALLEGRO_SAMPLE_ID;
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>An ALLEGRO_SAMPLE_ID represents a sample being played via al_play_sample(3alleg5). It can be used to later stop the sample with al_stop_sample(3alleg5). The underlying ALLEGRO_SAMPLE_INSTANCE can be extracted using al_lock_sample_id(3alleg5).</p>

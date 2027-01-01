---
title: "al_start_audio_recorder(3)"
name: "al_start_audio_recorder"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_start_audio_recorder/"
description: "al_start_audio_recorder – Allegro 5 API"
---

<p>al_start_audio_recorder – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
bool al_start_audio_recorder(ALLEGRO_AUDIO_RECORDER *r)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Begin recording into the fragment buffer. Once a complete fragment has been captured (as specified in al_create_audio_recorder(3alleg5)), an ALLEGRO_EVENT_AUDIO_RECORDER_FRAGMENT(3alleg5) event will be triggered.</p>
<p>Returns true if it was able to begin recording.</p> <h2>SINCE</h2>
<p>5.1.1</p> <p><i>[Unstable API]:</i> The API may need a slight redesign.</p>

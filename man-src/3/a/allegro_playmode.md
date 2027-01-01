---
title: "ALLEGRO_PLAYMODE(3)"
name: "allegro_playmode"
section: "3"
letter: "a"
url: "/docs/linux/man/3-allegro_playmode/"
description: "ALLEGRO_PLAYMODE – Allegro 5 API"
---

<p>ALLEGRO_PLAYMODE – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
enum ALLEGRO_PLAYMODE
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Sample and stream playback mode.</p>
<dl> 
<dt>•</dt> 
<dd>ALLEGRO_PLAYMODE_ONCE - the sample/stream is played from start to finish an then it stops.</dd> 
<dt>•</dt> 
<dd>ALLEGRO_PLAYMODE_LOOP - the sample/stream is played from start to finish (or between the two loop points). When it reaches the end, it restarts from the beginning.</dd> 
<dt>•</dt> 
<dd>ALLEGRO_PLAYMODE_LOOP_ONCE - just like ALLEGRO_PLAYMODE_ONCE, but respects the loop end point.</dd> 
<dt>•</dt> 
<dd>ALLEGRO_PLAYMODE_BIDIR - the sample is played from start to finish (or between the two loop points). When it reaches the end, it reverses the playback direction and plays until it reaches the beginning when it reverses the direction back to normal. This is mode is rarely supported for streams.</dd>
</dl>

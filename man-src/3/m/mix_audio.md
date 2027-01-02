---
title: "MIX_Audio(3)"
name: "mix_audio"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_audio/"
description: "MIX_Audio – An opaque object that represents audio data."
---

<p>MIX_Audio – An opaque object that represents audio data.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
typedef struct MIX_Audio MIX_Audio;</code></pre><h2>DESCRIPTION</h2>
<p>Generally you load audio data (in whatever file format) into SDL_mixer with <b>MIX_LoadAudio</b>() or one of its several variants, producing a <b>MIX_Audio</b> object.</p>
<p>A <b>MIX_Audio</b> represents static audio data; it could be background music, or maybe a laser gun sound effect. It is loaded into RAM and can be played multiple times, possibly on different tracks at the same time.</p>
<p>Unlike most other objects, <b>MIX_Audio</b> objects can be shared between mixers.</p>
 <h2>AVAILABILITY</h2>
<p>This datatype is available since SDL_mixer 3.0.0.</p>

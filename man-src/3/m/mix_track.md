---
title: "MIX_Track(3)"
name: "mix_track"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_track/"
description: "MIX_Track – An opaque object that represents a source of sound output to be mixed."
---

<p>MIX_Track – An opaque object that represents a source of sound output to be mixed.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
typedef struct MIX_Track MIX_Track;</code></pre><h2>DESCRIPTION</h2>
<p>A <b>MIX_Mixer</b> has an arbitrary number of tracks, and each track manages its own unique audio to be mixed together.</p>
<p>Tracks also have other properties: gain, loop points, fading, 3D position, and other attributes that alter the produced sound; many can be altered during playback.</p>
 <h2>AVAILABILITY</h2>
<p>This datatype is available since SDL_mixer 3.0.0.</p>

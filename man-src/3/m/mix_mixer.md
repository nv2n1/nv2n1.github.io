---
title: "MIX_Mixer(3)"
name: "mix_mixer"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_mixer/"
description: "MIX_Mixer – An opaque object that represents a mixer."
---

<p>MIX_Mixer – An opaque object that represents a mixer.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
typedef struct MIX_Mixer MIX_Mixer;</code></pre><h2>DESCRIPTION</h2>
<p>The <b>MIX_Mixer</b> is the toplevel object for this library. To use SDL_mixer, you must have at least one, but are allowed to have several. Each mixer is responsible for generating a single output stream of mixed audio, usually to an audio device for realtime playback.</p>
<p>Mixers are either created to feed an audio device (through <b>MIX_CreateMixerDevice</b>()), or to generate audio to a buffer in memory, where it can be used for anything (through <b>MIX_CreateMixer</b>()).</p>
 <h2>AVAILABILITY</h2>
<p>This datatype is available since SDL_mixer 3.0.0.</p>

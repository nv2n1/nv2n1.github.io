---
title: "MIX_AudioDecoder(3)"
name: "mix_audiodecoder"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_audiodecoder/"
description: "MIX_AudioDecoder – An opaque object that represents an audio decoder."
---

<p>MIX_AudioDecoder – An opaque object that represents an audio decoder.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
typedef struct MIX_AudioDecoder MIX_AudioDecoder;</code></pre><h2>DESCRIPTION</h2>
<p>Most apps won't need this, as SDL_mixer's usual interfaces will decode audio as needed. However, if one wants to decode an audio file into a memory buffer without playing it, this interface offers that.</p>
<p>These objects are created with <b>MIX_CreateAudioDecoder</b>() or <b>MIX_CreateAudioDecoder_IO</b>(), and then can use <b>MIX_DecodeAudio</b>() to retrieve the raw PCM data.</p>
 <h2>AVAILABILITY</h2>
<p>This struct is available since SDL_mixer 3.0.0.</p>

---
title: "MIX_GetMixerFormat(3)"
name: "mix_getmixerformat"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_getmixerformat/"
description: "MIX_GetMixerFormat – Get the audio format a mixer is generating."
---

<p>MIX_GetMixerFormat – Get the audio format a mixer is generating.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
bool MIX_GetMixerFormat(MIX_Mixer *mixer, SDL_AudioSpec *spec);</code></pre><h2>DESCRIPTION</h2>
<p>Generally you don't need this information, as SDL_mixer will convert data as necessary between inputs you provide and its output format, but it might be useful if trying to match your inputs to reduce conversion and resampling costs.</p>
<p>For mixers created with <b>MIX_CreateMixerDevice</b>(), this is the format of the audio device (and may change later if the device itself changes; SDL_mixer will seamlessly handle this change internally, though).</p>
<p>For mixers created with <b>MIX_CreateMixer</b>(), this is the format that <b>MIX_Generate</b>() will produce, as requested at create time, and does not change.</p>
<p>Note that internally, SDL_mixer will work in SDL_AUDIO_F32 format before outputting the format specified here, so it would be more efficient to match input data to that, not the final output format.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>mixer</i></dt> 
<dd>the mixer to query.</dd> 
<dt><i>spec</i></dt> 
<dd>where to store the mixer audio format.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>

---
title: "MIX_CreateMixer(3)"
name: "mix_createmixer"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_createmixer/"
description: "MIX_CreateMixer – Create a mixer that generates audio to a memory buffer."
---

<p>MIX_CreateMixer – Create a mixer that generates audio to a memory buffer.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
MIX_Mixer * MIX_CreateMixer(const SDL_AudioSpec *spec);</code></pre><h2>DESCRIPTION</h2>
<p>Usually you want <b>MIX_CreateMixerDevice</b>() instead of this function. The mixer created here can be used with <b>MIX_Generate</b>() to produce more data on demand, as fast as desired.</p>
<p>An audio format must be specified. This is the format it will output in. This cannot be NULL.</p>
<p>Once a mixer is created, next steps are usually to load audio (through <b>MIX_LoadAudio</b>() and friends), create a track <b></b>(<b>MIX_CreateTrack</b>()), and play that audio through that track.</p>
<p>When done with the mixer, it can be destroyed with <b>MIX_DestroyMixer</b>().</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>spec</i></dt> 
<dd>the audio format that mixer will generate.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a mixer that can be used to generate audio, or NULL on failure; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>MIX_CreateMixerDevice</b>(3), <b>MIX_DestroyMixer</b>(3)</p>
